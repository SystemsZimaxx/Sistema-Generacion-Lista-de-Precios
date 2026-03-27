import requests
import os
import time
from concurrent.futures import ThreadPoolExecutor
from app.config import *

DEFAULT_TIMEOUT = (10, 60)  # (connect, read) seconds

BASE_URL = os.getenv("SELLERCLOUD_BASE_URL")


def get_token():
    url = f"{BASE_URL}/rest/api/token"

    payload = {
        "username": SELLERCLOUD_USERNAME,
        "password": SELLERCLOUD_PASSWORD,
        "client_id": SELLERCLOUD_CLIENT_ID,
        "client_secret": SELLERCLOUD_CLIENT_SECRET
    }

    response = requests.post(url, json=payload, timeout=DEFAULT_TIMEOUT)

    if response.status_code != 200:
        raise Exception(f"Error obteniendo token: {response.text}")

    return response.json()["access_token"]


def get_saved_views(token):
    url = f"{BASE_URL}/rest/api/Catalog/Views"
    
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    response = requests.get(url, headers=headers, timeout=DEFAULT_TIMEOUT)
    
    if response.status_code != 200:
        raise Exception(f"Error obteniendo vistas: {response.text}")
        
    return response.json()


def get_products(token):
    url = f"{BASE_URL}/rest/api/Catalog/GetAllByView"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    params = {
        "viewID": SELLERCLOUD_VIEW_ID,
        "pageNumber": 1,
        "pageSize": 250
    }

    response = requests.get(url, headers=headers, params=params, timeout=DEFAULT_TIMEOUT)

    if response.status_code != 200:
        raise Exception(f"Error obteniendo productos: {response.text}")

    data = response.json()
    return data.get("Items", [])


def get_all_products(token, view_id, max_pages: int = 100):
    url = f"{BASE_URL}/rest/api/Catalog/GetAllByView"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    start_time = time.time()
    all_products = []

    # Función auxiliar para descargar una sola página
    def fetch_page(page):
        params = {
            "viewID": view_id,
            "pageNumber": page,
            "pageSize": 50  # SellerCloud hard-limits this to 50
        }
        try:
            resp = requests.get(url, headers=headers, params=params, timeout=DEFAULT_TIMEOUT)
        except requests.exceptions.Timeout as e:
            raise requests.exceptions.Timeout(f"Timeout consultando SellerCloud (página {page})") from e
        if resp.status_code != 200:
            print(f"Error en página {page}: {resp.text}")
            return []
        return resp.json().get("Items", [])

    page_number = 1
    chunk_size = 10  # Hacemos 10 peticiones a la vez (10 páginas * 50 = 500 productos por ciclo)
    
    with ThreadPoolExecutor(max_workers=chunk_size) as executor:
        while page_number <= max_pages:
            # Preparamos las páginas a consultar en este lote
            pages_to_fetch = list(range(page_number, page_number + chunk_size))
            
            # Ejecutamos las peticiones en paralelo (multihilo) y preservamos el orden
            results = list(executor.map(fetch_page, pages_to_fetch))
            
            stop_fetching = False
            total_in_batch = 0
            
            for items in results:
                if items:
                    all_products.extend(items)
                    total_in_batch += len(items)
                
                # Si una página vino vacía o con menos del límite, significa que es la última
                if len(items) < 50:
                    stop_fetching = True
                    break
                    
            print(f"Lote multi-hilo de páginas {page_number} a {page_number+chunk_size-1} -> Descargados {total_in_batch} productos.")

            if stop_fetching:
                break
                
            page_number += chunk_size

    end_time = time.time()
    duration = round(end_time - start_time, 2)

    print(f"TOTAL PRODUCTOS: {len(all_products)}")
    print(f"⏱ Tiempo total: {duration} segundos")

    return all_products