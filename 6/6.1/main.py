from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from secrets import compare_digest

app = FastAPI()
security = HTTPBasic()

# Фейковая база пользователей (username: password)
fake_users_db = {
    "admin": "secret123",
    "user": "mypass456"
}

def auth_user(credentials: HTTPBasicCredentials = Depends(security)):
    """Зависимость для аутентификации пользователя"""
    correct_password = fake_users_db.get(credentials.username)
    
    if correct_password is None:
        # Неправильное имя пользователя
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    
    # Сравнение паролей с защитой от тайминг-атак
    if not compare_digest(credentials.password, correct_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    
    return credentials.username

@app.get("/secret")
def get_secret(username: str = Depends(auth_user)):
    """Защищенный эндпоинт с секретным сообщением"""
    return {"message": "You got my secret, welcome"}