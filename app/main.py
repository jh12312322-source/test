from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
from app.db import get_conn
from datetime import datetime
import os

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.add_middleware(SessionMiddleware, secret_key=os.getenv("JWT_SECRET", "mysecret"), https_only=False)

ADMIN_USER = os.getenv("ADMIN_USER", "admin")
ADMIN_PASS = os.getenv("ADMIN_PASS", "123")

# 로그인 체크 함수 (로그인 안 되어 있으면 로그인 페이지로 이동)
def require_login(request: Request):
    if "user" not in request.session:
        return RedirectResponse(url="/login", status_code=302)
    return None

@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username == ADMIN_USER and password == ADMIN_PASS:
        request.session["user"] = username
        return RedirectResponse(url="/", status_code=302)
    return templates.TemplateResponse("login.html", {"request": request, "error": "아이디 또는 비밀번호가 틀립니다."})

@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=302)

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    redirect = require_login(request)
    if redirect:
        return redirect  # 로그인 안 되어 있으면 /login으로 이동

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT uuid, name, balance, last_updated FROM player_money")
    players = cursor.fetchall()
    cursor.close()
    conn.close()
    return templates.TemplateResponse("index.html", {"request": request, "players": players})

@app.post("/update_balance")
def update_balance(request: Request, uuid: str = Form(...), new_balance: float = Form(...)):
    redirect = require_login(request)
    if redirect:
        return redirect  # 로그인 안 되어 있으면 /login으로 이동

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM player_money WHERE uuid=%s", (uuid,))
    player = cursor.fetchone()
    if not player:
        cursor.close()
        conn.close()
        return JSONResponse({"error": "찾을 수 없음"}, status_code=404)

    cursor.execute(
        "UPDATE player_money SET balance=%s, last_updated=%s WHERE uuid=%s",
        (new_balance, datetime.now(), uuid)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return JSONResponse({"uuid": uuid, "new_balance": new_balance})
