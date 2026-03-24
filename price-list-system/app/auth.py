from fastapi import Header, HTTPException, Depends
from app.firebase_admin_config import verify_id_token

def verify_firebase_token(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid Authorization header")

    token = authorization.split("Bearer ")[1].strip()

    if not token:
        raise HTTPException(status_code=401, detail="Missing token")

    try:
        decoded_token = verify_id_token(token)
        return decoded_token
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Token verification failed: {str(e)}")

def require_admin(user=Depends(verify_firebase_token)):
    role = user.get("role", "user")
    if role != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user