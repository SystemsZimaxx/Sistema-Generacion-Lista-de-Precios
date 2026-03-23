import os
import firebase_admin
from firebase_admin import credentials, auth

FIREBASE_SERVICE_ACCOUNT_PATH = os.getenv("FIREBASE_SERVICE_ACCOUNT_PATH")

if not FIREBASE_SERVICE_ACCOUNT_PATH:
    raise Exception("FIREBASE_SERVICE_ACCOUNT_PATH no está configurado")

if not firebase_admin._apps:
    cred = credentials.Certificate(FIREBASE_SERVICE_ACCOUNT_PATH)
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
