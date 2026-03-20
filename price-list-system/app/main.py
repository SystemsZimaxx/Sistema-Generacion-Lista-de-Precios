from fastapi import FastAPI, HTTPException
from app.sellercloud import get_token, get_all_products, get_products
from app.pricing import calculate_price
from app.excel import generate_excel
from app.lists_config import LISTS

app = FastAPI()


@app.get("/")
def root():
    return {"message": "API funcionando"}


@app.get("/test-fast")
def test_fast():
    token = get_token()
    products = get_products(token)

    results = []

    for p in products:
        avcost = p.get("AverageCost")
        price = calculate_price(avcost)

        results.append({
            "sku": p.get("ID"),
            "avcost": avcost,
            "price": price
        })

    return {
        "total": len(results),
        "data": results[:10]
    }


@app.get("/products")
def products(max_pages: int = 50):
    token = get_token()
    products = get_all_products(token, LISTS[0]["view_id"], max_pages)

    return {
        "total": len(products),
        "sample": products[0] if products else None
    }


@app.get("/test-sellercloud")
def test_sellercloud():
    token = get_token()
    products = get_all_products(token, LISTS[0]["view_id"])

    return {
        "total": len(products),
        "sample": products[0] if products else None
    }


@app.get("/generate-excel/{list_name}")
def generate_excel_file(list_name: str):
    selected_list = next((lst for lst in LISTS if lst["file_name"] == list_name), None)

    if not selected_list:
        raise HTTPException(status_code=404, detail=f"Lista no encontrada: {list_name}")

    token = get_token()
    products = get_all_products(token, selected_list["view_id"])

    results = []

    for p in products:
        avcost = p.get("AverageCost")
        price = calculate_price(avcost)

        results.append({
            "SKU": p.get("ID"),
            "Name": p.get("ProductName"),
            "AVCost": avcost,
            "Price": price
        })

    file_path = generate_excel(results, list_name)

    return {
        "message": "Excel generado",
        "file": file_path,
        "total_products": len(results)
    }


@app.get("/generate-all-lists")
def generate_all_lists():
    token = get_token()
    results = []

    for lst in LISTS:
        print(f"Generando {lst['name']}...")

        products = get_all_products(token, lst["view_id"])

        processed = []
        for p in products:
            avcost = p.get("AverageCost", 0)
            price = calculate_price(avcost)

            processed.append({
                "sku": p.get("ID"),
                "name": p.get("ProductName"),
                "avcost": avcost,
                "price": price
            })

        file_path = generate_excel(processed, lst["name"])

        results.append({
            "list": lst["name"],
            "file": file_path,
            "total_products": len(processed)
        })

    return results