import os
from datetime import datetime
from app.sharepoint_graph import upload_file_to_sharepoint

STORAGE_MODE = os.getenv("STORAGE_MODE", "local")
SHAREPOINT_FOLDER = os.getenv("SHAREPOINT_FOLDER")
PRODUCTION_TEMP_FOLDER = os.getenv("PRODUCTION_TEMP_FOLDER", "temp_exports")


def build_file_name(file_name: str) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    return f"{file_name}_{timestamp}.xlsx"


def save_file_local(file_bytes: bytes, final_name: str) -> str:
    if not SHAREPOINT_FOLDER:
        raise Exception("SHAREPOINT_FOLDER no está configurado")

    os.makedirs(SHAREPOINT_FOLDER, exist_ok=True)
    file_path = os.path.join(SHAREPOINT_FOLDER, final_name)

    with open(file_path, "wb") as f:
        f.write(file_bytes)

    return file_path


def save_file_production(file_bytes: bytes, final_name: str) -> str:
    return upload_file_to_sharepoint(file_bytes, final_name)


def save_file(file_bytes: bytes, file_name: str) -> str:
    final_name = build_file_name(file_name)

    if STORAGE_MODE == "local":
        return save_file_local(file_bytes, final_name)
    elif STORAGE_MODE == "production":
        return save_file_production(file_bytes, final_name)
    else:
        raise Exception(f"STORAGE_MODE inválido: {STORAGE_MODE}")