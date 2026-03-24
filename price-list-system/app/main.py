from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

from app.lists_config import LISTS as PRICE_LISTS
from app.sellercloud import get_token, get_all_products
from app.pricing import calculate_price
from app.excel import generate_excel
from app.storage import STORAGE_MODE
from app.auth import verify_firebase_token, require_admin
from app.firebase_admin_config import (
    list_all_users,
    create_firebase_user,
    delete_firebase_user,
    set_user_role,
)

app = FastAPI(title="Price List System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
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
            for item in PRICE_LISTS
        ]
    }

@app.post("/generate-list")
def generate_list(payload: GenerateListRequest, user=Depends(verify_firebase_token)):
    list_name = payload.list_name
    order_size_code = payload.order_size_code

    config = next((item for item in PRICE_LISTS if item["name"] == list_name), None)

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

    try:
        token = get_token()
        products = get_all_products(token, view_id=view_id, max_pages=100)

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

        user_identifier = user.get("email") or user.get("uid") or "unknown_user"

        file_path = generate_excel(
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
            "file_name": os.path.basename(file_path),
            "sharepoint_url": file_path if STORAGE_MODE == "production" else None,
            "message": "List generated successfully"
        }

    except Exception as e:
        error_text = str(e)

        if "token" in error_text.lower() or "auth" in error_text.lower():
            raise HTTPException(status_code=401, detail=f"Error de autenticación: {error_text}")
        elif "sharepoint" in error_text.lower():
            raise HTTPException(status_code=500, detail=f"Error al subir a SharePoint: {error_text}")
        elif "sellercloud" in error_text.lower() or "productos" in error_text.lower():
            raise HTTPException(status_code=500, detail=f"Error al consultar Sellercloud: {error_text}")
        else:
            raise HTTPException(status_code=500, detail=f"Error interno: {error_text}")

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