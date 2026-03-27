from fastapi import FastAPI, HTTPException, Depends, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import requests
import os

from app.firestore_lists import (
    build_lists_with_order_sizes, 
    create_list, 
    create_pricing_rule,
    get_all_lists,
    get_all_pricing_rules,
    update_list,
    update_pricing_rule,
    delete_list,
    delete_pricing_rule
)
from app.sellercloud import get_token, get_all_products, get_saved_views
from app.pricing import calculate_price
from app.excel import generate_excel
from app.storage import STORAGE_MODE
from app.auth import verify_firebase_token, require_admin
from app.sharepoint_graph import download_file_from_sharepoint
from app.firebase_admin_config import (
    list_all_users,
    create_firebase_user,
    delete_firebase_user,
    set_user_role,
)

app = FastAPI(title="Price List System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateListRequest(BaseModel):
    list_name: str
    order_size_code: str

class CreateUserRequest(BaseModel):
    email: str
    password: str
    role: str

class UpdateUserRoleRequest(BaseModel):
    role: str

class CreateListRequest(BaseModel):
    name: str
    code: str
    file_name: str
    view_id: int
    sort_order: int
    active: bool = True

class CreatePricingRuleRequest(BaseModel):
    list_code: str
    order_size_code: str
    order_size_label: str
    profit_below_50: float
    profit_50_or_more: float
    sort_order: int
    active: bool = True

class UpdateListRequest(BaseModel):
    name: Optional[str] = None
    file_name: Optional[str] = None
    view_id: Optional[int] = None
    sort_order: Optional[int] = None
    active: Optional[bool] = None

class UpdatePricingRuleRequest(BaseModel):
    order_size_label: Optional[str] = None
    profit_below_50: Optional[float] = None
    profit_50_or_more: Optional[float] = None
    sort_order: Optional[int] = None
    active: Optional[bool] = None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/me")
def me(user=Depends(verify_firebase_token)):
    return {
        "uid": user.get("uid"),
        "email": user.get("email"),
        "role": user.get("role", "user")
    }

@app.get("/lists")
def get_lists(user=Depends(verify_firebase_token)):
    price_lists = build_lists_with_order_sizes()

    return {
        "lists": [
            {
                "name": item["name"],
                "code": item["code"],
                "file_name": item["file_name"],
                "order_sizes": [
                    {
                        "label": size["label"],
                        "code": size["code"],
                    }
                    for size in item.get("order_sizes", [])
                ]
            }
            for item in price_lists
        ]
    }

@app.post("/generate-list")
def generate_list(payload: GenerateListRequest, user=Depends(verify_firebase_token)):
    price_lists = build_lists_with_order_sizes()

    list_name = payload.list_name
    order_size_code = payload.order_size_code

    config = next((item for item in price_lists if item["name"] == list_name), None)

    if not config:
        raise HTTPException(status_code=404, detail="List not found")

    order_size = next(
        (item for item in config.get("order_sizes", []) if item["code"] == order_size_code),
        None
    )

    if not order_size:
        raise HTTPException(status_code=404, detail="Order size not found")

    view_id = config["view_id"]
    file_name = config["file_name"]

    profit_below_50 = order_size["profit_below_50"]
    profit_50_or_more = order_size["profit_50_or_more"]

    user_identifier = user.get("email") or user.get("uid") or "unknown_user"

    try:
        token = get_token()
        products = get_all_products(token, view_id=view_id, max_pages=100)

        if not products or len(products) == 0:
            raise HTTPException(status_code=400, detail=f"No se pudieron descargar productos. Verifica que el View ID '{view_id}' sea válido y contenga información en SellerCloud.")

        excel_data = []

        for product in products:
            average_cost = product.get("AverageCost")
            price = calculate_price(
                average_cost,
                profit_below_50=profit_below_50,
                profit_50_or_more=profit_50_or_more,
            )

            excel_data.append({
                "UPC": product.get("UPC"),
                "Sku": product.get("ID"),
                "Brand": product.get("BrandName") or product.get("Manufacturer"),
                "Title Product": product.get("ProductName"),
                "price": price,
                "Type": "Available",
                "Qty": "",
                "Total Price": 0,
            })

        file_path, actual_file_name = generate_excel(
            data=excel_data,
            file_name=file_name,
            list_title=list_name,
            user_identifier=user_identifier
        )

        return {
            "success": True,
            "list_name": list_name,
            "order_size_code": order_size_code,
            "order_size_label": order_size["label"],
            "file_name": actual_file_name,
            "sharepoint_url": file_path if STORAGE_MODE == "production" else None,
            "message": "List generated successfully"
        }

    except requests.exceptions.Timeout as e:
        raise HTTPException(status_code=504, detail=str(e))
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Error comunicándose con SellerCloud: {e}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/download/{file_name}")
def download_generated_file(file_name: str, user=Depends(verify_firebase_token)):
    if STORAGE_MODE != "production":
        raise HTTPException(status_code=400, detail="Descarga directa solo disponible en producción")

    try:
        file_bytes = download_file_from_sharepoint(file_name)
        return Response(
            content=file_bytes,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": f"attachment; filename=\"{file_name}\""},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/admin/users")
def admin_list_users(user=Depends(require_admin)):
    firebase_users = list_all_users()

    result = []
    for u in firebase_users:
        role = "user"
        if u.custom_claims and u.custom_claims.get("role"):
            role = u.custom_claims.get("role")

        result.append({
            "uid": u.uid,
            "email": u.email,
            "disabled": u.disabled,
            "role": role,
        })

    return {"users": result}

@app.post("/admin/users")
def admin_create_user(payload: CreateUserRequest, user=Depends(require_admin)):
    if payload.role not in ["admin", "user"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    try:
        created_user = create_firebase_user(payload.email, payload.password)
        set_user_role(created_user.uid, payload.role)

        return {
            "success": True,
            "uid": created_user.uid,
            "email": created_user.email,
            "role": payload.role,
            "message": "User created successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/admin/users/{uid}")
def admin_delete_user(uid: str, user=Depends(require_admin)):
    try:
        if uid == user.get("uid"):
            raise HTTPException(status_code=400, detail="No puedes eliminar tu propio usuario")

        firebase_users = list_all_users()

        admin_users = []
        for u in firebase_users:
            role = "user"
            if u.custom_claims and u.custom_claims.get("role"):
                role = u.custom_claims.get("role")
            if role == "admin":
                admin_users.append(u)

        target_user = next((u for u in firebase_users if u.uid == uid), None)

        if not target_user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        target_role = "user"
        if target_user.custom_claims and target_user.custom_claims.get("role"):
            target_role = target_user.custom_claims.get("role")

        if target_role == "admin" and len(admin_users) <= 1:
            raise HTTPException(status_code=400, detail="No puedes eliminar al último administrador")

        delete_firebase_user(uid)

        return {
            "success": True,
            "message": "User deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.patch("/admin/users/{uid}/role")
def admin_update_user_role(uid: str, payload: UpdateUserRoleRequest, user=Depends(require_admin)):
    if payload.role not in ["admin", "user"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    try:
        firebase_users = list_all_users()

        target_user = next((u for u in firebase_users if u.uid == uid), None)

        if not target_user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        current_role = "user"
        if target_user.custom_claims and target_user.custom_claims.get("role"):
            current_role = target_user.custom_claims.get("role")

        admin_users = []
        for u in firebase_users:
            role = "user"
            if u.custom_claims and u.custom_claims.get("role"):
                role = u.custom_claims.get("role")
            if role == "admin":
                admin_users.append(u)

        if current_role == "admin" and payload.role == "user" and len(admin_users) <= 1:
            raise HTTPException(status_code=400, detail="No puedes quitar el rol al último administrador")

        set_user_role(uid, payload.role)

        return {
            "success": True,
            "uid": uid,
            "role": payload.role,
            "message": "Role updated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/admin/lists")
def admin_create_list(payload: CreateListRequest, user=Depends(require_admin)):
    try:
        price_lists = build_lists_with_order_sizes()

        existing = next((item for item in price_lists if item["code"] == payload.code), None)
        if existing:
            raise HTTPException(status_code=400, detail="Ya existe una lista con ese code")

        create_list({
            "name": payload.name,
            "code": payload.code,
            "file_name": payload.file_name,
            "view_id": payload.view_id,
            "sort_order": payload.sort_order,
            "active": payload.active,
        })

        return {
            "success": True,
            "message": "Lista creada correctamente"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/admin/pricing-rules")
def admin_create_pricing_rule(payload: CreatePricingRuleRequest, user=Depends(require_admin)):
    try:
        price_lists = build_lists_with_order_sizes()

        target_list = next((item for item in price_lists if item["code"] == payload.list_code), None)
        if not target_list:
            raise HTTPException(status_code=404, detail="La lista no existe")

        existing_rule = next(
            (
                rule for rule in target_list.get("order_sizes", [])
                if rule["code"] == payload.order_size_code
            ),
            None
        )

        if existing_rule:
            raise HTTPException(status_code=400, detail="Ya existe una regla con ese código para esta lista")

        create_pricing_rule({
            "list_code": payload.list_code,
            "order_size_code": payload.order_size_code,
            "order_size_label": payload.order_size_label,
            "profit_below_50": payload.profit_below_50,
            "profit_50_or_more": payload.profit_50_or_more,
            "sort_order": payload.sort_order,
            "active": payload.active,
            "updated_by": user.get("email") or user.get("uid") or "unknown_user",
        })

        return {
            "success": True,
            "message": "Regla de pricing creada correctamente"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/admin/sellercloud-views")
def admin_get_sellercloud_views(user=Depends(require_admin)):
    try:
        token = get_token()
        views = get_saved_views(token)
        return {"views": views}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/admin/lists")
def admin_get_lists(user=Depends(require_admin)):
    try:
        items = get_all_lists()
        return {"lists": items}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/admin/pricing-rules")
def admin_get_pricing_rules(user=Depends(require_admin)):
    try:
        items = get_all_pricing_rules()
        return {"pricing_rules": items}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.patch("/admin/lists/{code}")
def admin_update_list(code: str, payload: UpdateListRequest, user=Depends(require_admin)):
    try:
        existing_lists = get_all_lists()
        target = next((item for item in existing_lists if item.get("code") == code), None)

        if not target:
            raise HTTPException(status_code=404, detail="La lista no existe")

        if hasattr(payload, "model_dump"):
            update_data = payload.model_dump(exclude_unset=True)
        else:
            update_data = payload.dict(exclude_unset=True)

        # Avoid overwriting fields with explicit nulls
        update_data = {k: v for k, v in update_data.items() if v is not None}

        if not update_data:
            raise HTTPException(status_code=400, detail="No hay campos para actualizar")

        update_list(code, update_data)

        return {
            "success": True,
            "message": "Lista actualizada correctamente"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.patch("/admin/pricing-rules/{list_code}/{order_size_code}")
def admin_update_pricing_rule(
    list_code: str,
    order_size_code: str,
    payload: UpdatePricingRuleRequest,
    user=Depends(require_admin),
):
    try:
        existing_rules = get_all_pricing_rules()
        target = next(
            (
                item for item in existing_rules
                if item.get("list_code") == list_code and item.get("order_size_code") == order_size_code
            ),
            None
        )

        if not target:
            raise HTTPException(status_code=404, detail="La regla de pricing no existe")

        if hasattr(payload, "model_dump"):
            update_data = payload.model_dump(exclude_unset=True)
        else:
            update_data = payload.dict(exclude_unset=True)

        update_data = {k: v for k, v in update_data.items() if v is not None}
        update_data["updated_by"] = user.get("email") or user.get("uid") or "unknown_user"

        # We always update updated_by, but require at least one real field too
        if len(update_data.keys()) == 1:
            raise HTTPException(status_code=400, detail="No hay campos para actualizar")

        update_pricing_rule(list_code, order_size_code, update_data)

        return {
            "success": True,
            "message": "Regla de pricing actualizada correctamente"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/admin/lists/{code}")
def admin_delete_list(code: str, user=Depends(require_admin)):
    try:
        existing_rules = get_all_pricing_rules()
        linked_rules = [rule for rule in existing_rules if rule.get("list_code") == code]

        if linked_rules:
            raise HTTPException(
                status_code=400,
                detail="No se puede eliminar la lista porque todavía tiene pricing rules asociadas"
            )

        delete_list(code)

        return {
            "success": True,
            "message": "Lista eliminada correctamente"
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/admin/pricing-rules/{list_code}/{order_size_code}")
def admin_delete_pricing_rule(list_code: str, order_size_code: str, user=Depends(require_admin)):
    try:
        delete_pricing_rule(list_code, order_size_code)

        return {
            "success": True,
            "message": "Regla de pricing eliminada correctamente"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))