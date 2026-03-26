import os
import json
from google.cloud import firestore
from google.oauth2 import service_account
from dotenv import load_dotenv
load_dotenv()

FIREBASE_SERVICE_ACCOUNT_JSON = os.getenv("FIREBASE_SERVICE_ACCOUNT_JSON")
FIREBASE_SERVICE_ACCOUNT_PATH = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")

if FIREBASE_SERVICE_ACCOUNT_JSON:
    creds_info = json.loads(FIREBASE_SERVICE_ACCOUNT_JSON)
    credentials = service_account.Credentials.from_service_account_info(creds_info)
elif FIREBASE_SERVICE_ACCOUNT_PATH:
    credentials = service_account.Credentials.from_service_account_file(
        FIREBASE_SERVICE_ACCOUNT_PATH
    )
else:
    raise Exception("Las credenciales de Firebase no estÃ¡n configuradas (falta JSON o PATH)")

db = firestore.Client(credentials=credentials)