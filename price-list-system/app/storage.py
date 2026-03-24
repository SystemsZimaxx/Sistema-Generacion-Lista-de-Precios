import os
import re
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
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_user = sanitize_filename_part(user_identifier)
    return f"{file_name}_{timestamp}_{safe_user}.xlsx"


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


def save_file(file_bytes: bytes, file_name: str, user_identifier: str = "unknown_user") -> str:
    final_name = build_file_name(file_name, user_identifier)

    if STORAGE_MODE == "local":
        return save_file_local(file_bytes, final_name)
    elif STORAGE_MODE == "production":
        return save_file_production(file_bytes, final_name)
    else:
        raise Exception(f"STORAGE_MODE inválido: {STORAGE_MODE}")