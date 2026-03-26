import os
import json
import firebase_admin
from firebase_admin import credentials, auth

FIREBASE_SERVICE_ACCOUNT_JSON = os.getenv("FIREBASE_SERVICE_ACCOUNT_JSON")
FIREBASE_SERVICE_ACCOUNT_PATH = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")

if not firebase_admin._apps:
    if FIREBASE_SERVICE_ACCOUNT_JSON:
        cert_dict = json.loads(FIREBASE_SERVICE_ACCOUNT_JSON)
        cred = credentials.Certificate(cert_dict)
    elif FIREBASE_SERVICE_ACCOUNT_PATH:
        cred = credentials.Certificate(FIREBASE_SERVICE_ACCOUNT_PATH)
    else:
        raise Exception("Credenciales de Firebase no configuradas (se requiere PATH o JSON)")
    
    firebase_admin.initialize_app(cred)

def verify_id_token(id_token: str):
    return auth.verify_id_token(id_token)

def get_user_by_uid(uid: str):
    return auth.get_user(uid)

def list_all_users():
    users = []
    page = auth.list_users()

    while page:
        users.extend(page.users)
        page = page.get_next_page()

    return users

def create_firebase_user(email: str, password: str):
    return auth.create_user(email=email, password=password)

def delete_firebase_user(uid: str):
    auth.delete_user(uid)

def set_user_role(uid: str, role: str):
    auth.set_custom_user_claims(uid, {"role": role})
