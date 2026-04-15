import time
import uuid
from datetime import datetime
from typing import Optional

from fastapi import FastAPI, HTTPException, Response, Depends, Form, Cookie, Request
from fastapi.responses import JSONResponse
from itsdangerous import Signer, BadSignature
from pydantic import ValidationError

from models import UserCreate, CommonHeaders

app = FastAPI(title="FastAPI KR2")

# ==========================================
# Задание 3.1
# ==========================================
@app.post("/create_user")
def create_user(user: UserCreate):
    return user

# ==========================================
# Задание 3.2
# ==========================================
sample_products = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99}
]

@app.get("/products/search")
def search_products(keyword: str, category: Optional[str] = None, limit: int = 10):
    results = []
    for p in sample_products:
        if keyword.lower() in p["name"].lower():
            if category is None or p["category"].lower() == category.lower():
                results.append(p)
    return results[:limit]

@app.get("/product/{product_id}")
def get_product(product_id: int):
    for p in sample_products:
        if p["product_id"] == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

# ==========================================
# Задание 5.1, 5.2, 5.3
# ==========================================
SECRET_KEY = "super_secret_key_for_cookie_signing"
signer = Signer(SECRET_KEY)

def create_session_token(user_id: str, timestamp: float) -> str:
    # Формат: <user_id>.<timestamp>
    unsigned_value = f"{user_id}.{int(timestamp)}"
    # Возвращает: <user_id>.<timestamp>.<signature>
    return signer.sign(unsigned_value).decode()

def verify_session_token(token: str):
    try:
        # Проверяет подпись и возвращает исходную строку <user_id>.<timestamp>
        unsigned_value = signer.unsign(token).decode()
        parts = unsigned_value.split('.')
        if len(parts) != 2:
            return None
        return parts[0], float(parts[1]) # user_id, timestamp
    except (BadSignature, ValueError, IndexError):
        return None

@app.post("/login")
def login(response: Response, username: str = Form(...), password: str = Form(...)):
    if username == "user123" and password == "password123":
        user_id = str(uuid.uuid4())
        current_time = time.time()
        
        token = create_session_token(user_id, current_time)
        response.set_cookie(
            key="session_token", 
            value=token, 
            httponly=True, 
            secure=False,
            max_age=300
        )
        return {"message": "Login successful", "session_token": token}
    
    raise HTTPException(status_code=401, detail="Unauthorized")

@app.get("/profile")
@app.get("/user")
def get_profile(request: Request, response: Response):
    session_token = request.cookies.get("session_token")
    if not session_token:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    result = verify_session_token(session_token)
    if not result:
        # Если подпись неверна - статус 401 и сообщение "Invalid session"
        return JSONResponse(content={"message": "Invalid session"}, status_code=401)
    
    user_id, last_activity = result
    current_time = time.time()
    
    # Сессия автоматически завершается через 5 минут (300 сек)
    if current_time - last_activity >= 300:
        return JSONResponse(content={"message": "Session expired"}, status_code=401)
    
    # Обновление сессии, если прошло >= 3 минут, но < 5 минут
    if current_time - last_activity >= 180:
        new_token = create_session_token(user_id, current_time)
        response.set_cookie(
            key="session_token", 
            value=new_token, 
            httponly=True, 
            secure=False,
            max_age=300
        )
        
    return {"user_id": user_id, "message": "Profile data"}

# ==========================================
# Задание 5.4, 5.5
# ==========================================
def get_headers_strictly(request: Request):
    user_agent = request.headers.get("user-agent")
    accept_language = request.headers.get("accept-language")
    
    if not user_agent or not accept_language:
        raise HTTPException(status_code=400, detail="Missing required headers")
        
    try:
        headers = CommonHeaders(**{"user-agent": user_agent, "accept-language": accept_language})
        return headers
    except ValidationError:
        raise HTTPException(status_code=400, detail="Invalid Accept-Language format")

@app.get("/headers")
def get_headers_route(headers: CommonHeaders = Depends(get_headers_strictly)):
    return {
        "User-Agent": headers.user_agent,
        "Accept-Language": headers.accept_language
    }

@app.get("/info")
def get_info_route(
    response: Response,
    headers: CommonHeaders = Depends(get_headers_strictly)
):
    current_time = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    response.headers["X-Server-Time"] = current_time
    
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": headers.user_agent,
            "Accept-Language": headers.accept_language
        }
    }
