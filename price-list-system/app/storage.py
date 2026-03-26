import os
import re
import uuid
from datetime import datetime
from app.sharepoint_graph import upload_file_to_sharepoint

STORAGE_MODE = os.getenv("STORAGE_MODE", "local")
SHAREPOINT_FOLDER = os.getenv("SHAREPOINT_FOLDER")
PRODUCTION_TEMP_FOLDER = os.getenv("PRODUCTION_TEMP_FOLDER", "temp_exports")


def sanitize_filename_part(value: str) -> str:
    if not value:
        return "unknown_user"

    value = value.strip().lower()
    value = re.sub(r"[^a-zA-Z0-9_-]+", "_", value)
    value = re.sub(r"_+", "_", value).strip("_")

    return value or "unknown_user"


def build_file_name(file_name: str, user_identifier: str = "unknown_user") -> str:
    # Se añade %f (microsegundos) y un uuid corto para evitar colisiones exactas en concurrencia
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    short_uuid = str(uuid.uuid4())[:6]
    safe_user = sanitize_filename_part(user_identifier)
    final_name = f"{file_name}_{timestamp}_{short_uuid}_{safe_user}.xlsx"
    print(f"[STORAGE-LOG] Constructor de nombre generado: {final_name}")
    return final_name


def save_file_local(file_bytes: bytes, final_name: str) -> str:
    if not SHAREPOINT_FOLDER:
        raise Exception("SHAREPOINT_FOLDER no está configurado")

    os.makedirs(SHAREPOINT_FOLDER, exist_ok=True)
    file_path = os.path.join(SHAREPOINT_FOLDER, final_name)
    print(f"[STORAGE-LOG] Guardando localmente en ruta: {file_path}")

    with open(file_path, "wb") as f:
        f.write(file_bytes)

    return file_path


def save_file_production(file_bytes: bytes, final_name: str) -> str:
    print(f"[STORAGE-LOG] Iniciando subida a SharePoint con nombre: {final_name}")
    upload_url = upload_file_to_sharepoint(file_bytes, final_name)
    print(f"[STORAGE-LOG] Subida exitosa a SharePoint. URL/Path: {upload_url}")
    return upload_url


def save_file(file_bytes: bytes, file_name: str, user_identifier: str = "unknown_user") -> tuple:
    print(f"\n--- [STORAGE-LOG] Iniciando guardado de archivo ---")
    print(f"[STORAGE-LOG] Parametros recibidos -> file_name: {file_name}, user: {user_identifier}, size: {len(file_bytes)} bytes")
    
    final_name = build_file_name(file_name, user_identifier)

    if STORAGE_MODE == "local":
        return save_file_local(file_bytes, final_name), final_name
    elif STORAGE_MODE == "production":
        return save_file_production(file_bytes, final_name), final_name
    else:
        raise Exception(f"STORAGE_MODE inválido: {STORAGE_MODE}")