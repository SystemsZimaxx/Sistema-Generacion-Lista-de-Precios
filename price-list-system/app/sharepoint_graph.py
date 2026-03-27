import os
import requests

DEFAULT_TIMEOUT = (10, 60)  # (connect, read) seconds

TENANT_ID = os.getenv("MS_TENANT_ID")
CLIENT_ID = os.getenv("MS_CLIENT_ID")
CLIENT_SECRET = os.getenv("MS_CLIENT_SECRET")

SITE_ID = os.getenv("SHAREPOINT_SITE_ID")
DRIVE_ID = os.getenv("SHAREPOINT_DRIVE_ID")
FOLDER_PATH = os.getenv("SHAREPOINT_FOLDER_PATH", "Listas")


def get_graph_token():
    url = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"

    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope": "https://graph.microsoft.com/.default",
        "grant_type": "client_credentials"
    }

    response = requests.post(url, data=data, timeout=DEFAULT_TIMEOUT)

    if response.status_code != 200:
        raise Exception(f"Error obteniendo token Graph: {response.text}")

    return response.json()["access_token"]


def upload_file_to_sharepoint(file_bytes: bytes, final_name: str) -> str:
    token = get_graph_token()

    upload_url = (
        f"https://graph.microsoft.com/v1.0/sites/{SITE_ID}/drives/{DRIVE_ID}"
        f"/root:/{FOLDER_PATH}/{final_name}:/content"
    )

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    }

    response = requests.put(upload_url, headers=headers, data=file_bytes, timeout=DEFAULT_TIMEOUT)

    if response.status_code not in [200, 201]:
        raise Exception(f"Error subiendo archivo a SharePoint: {response.text}")

    data = response.json()
    return data.get("webUrl") or data.get("id") or final_name


def download_file_from_sharepoint(final_name: str) -> bytes:
    token = get_graph_token()

    download_url = (
        f"https://graph.microsoft.com/v1.0/sites/{SITE_ID}/drives/{DRIVE_ID}"
        f"/root:/{FOLDER_PATH}/{final_name}:/content"
    )

    headers = {
        "Authorization": f"Bearer {token}",
    }

    response = requests.get(download_url, headers=headers, timeout=DEFAULT_TIMEOUT)

    if response.status_code != 200:
        raise Exception(f"Error descargando archivo desde SharePoint: {response.text}")

    return response.content