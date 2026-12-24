'''
Starts a hello world webserver.

'''
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import sqlite3
import uvicorn

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Internal server error always means python error inside of function that
# corresponds to the route/page you are connecting to
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    con = sqlite3.connect('twitter_clone.db')
    cur = con.cursor()

    sql = """
    SELECT messages.message, messages.created_at, users.username, users.age
    FROM messages
    JOIN users ON messages.sender_id = users.id
    ORDER BY messages.created_at DESC;
    """
    cur.execute(sql)

    messages = []
    for row in cur.fetchall():
        messages.append({
            'text':      row[0],
            'timestamp': row[1],
            'username':  row[2],
            'age':       row[3],
        })

    con.close()

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "is_logged_in": False,
            "messages": messages,
        }
    )

@app.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    return templates.TemplateResponse(
        request = request,
        name = "login.html",
        context = {
            "is_logged_in": False
        }
    )

@app.get("/logout", response_class=HTMLResponse)
async def logout(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="logout.html",
        context={
            "is_logged_in": True
        }
    )

@app.get("/create_message", response_class=HTMLResponse)
async def create_message(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="create_message.html",
        context={
            "is_logged_in": True
        }
    )

@app.get("/create_user", response_class=HTMLResponse)
async def create_user(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="create_user.html",
        context={
            "is_logged_in": False
        }
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)

