import requests
import os

SHAREPOINT_SITE = os.getenv("SHAREPOINT_SITE")
SHAREPOINT_LIST = os.getenv("SHAREPOINT_LIST")
SHAREPOINT_TOKEN = os.getenv("SHAREPOINT_TOKEN")


def get_price_lists():
    url = f"{SHAREPOINT_SITE}/_api/web/lists/getbytitle('{SHAREPOINT_LIST}')/items"

    headers = {
        "Authorization": f"Bearer {SHAREPOINT_TOKEN}",
        "Accept": "application/json;odata=verbose"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception(f"Error SharePoint: {response.text}")

    data = response.json()

    return data["d"]["results"]