import requests
import os
import time
from app.config import *

BASE_URL = os.getenv("SELLERCLOUD_BASE_URL")


def get_token():
    url = f"{BASE_URL}/rest/api/token"

    payload = {
        "username": SELLERCLOUD_USERNAME,
        "password": SELLERCLOUD_PASSWORD,
        "client_id": SELLERCLOUD_CLIENT_ID,
        "client_secret": SELLERCLOUD_CLIENT_SECRET
    }

    response = requests.post(url, json=payload)

    if response.status_code != 200:
        raise Exception(f"Error obteniendo token: {response.text}")

    return response.json()["access_token"]


def get_products(token):
    url = f"{BASE_URL}/rest/api/Catalog/GetAllByView"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    params = {
        "viewID": SELLERCLOUD_VIEW_ID,
        "pageNumber": 1,
        "pageSize": 100
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        raise Exception(f"Error obteniendo productos: {response.text}")

    data = response.json()
    return data.get("Items", [])


def get_all_products(token, view_id, max_pages: int = 100):
    url = f"{BASE_URL}/rest/api/Catalog/GetAllByView"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    page_number = 1
    all_products = []

    start_time = time.time()

    while page_number <= max_pages:
        params = {
            "viewID": view_id,
            "pageNumber": page_number,
            "pageSize": 100
        }

        response = requests.get(url, headers=headers, params=params)

        if response.status_code != 200:
            raise Exception(f"Error obteniendo productos: {response.text}")

        data = response.json()
        items = data.get("Items", [])

        if not items:
            break

        all_products.extend(items)

        print(f"Página {page_number} → {len(items)} productos")

        if len(items) < 50:
            break

        page_number += 1

    end_time = time.time()
    duration = round(end_time - start_time, 2)

    print(f"TOTAL PRODUCTOS: {len(all_products)}")
    print(f"⏱ Tiempo total: {duration} segundos")

    return all_products