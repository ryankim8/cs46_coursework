'''
Starts a hello world webserver.

'''
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import uvicorn

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Internal server error always means python error inside of function that
# corresponds to the route/page you are connecting to
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    is_logged_in = False
    return templates.TemplateResponse(
        request = request,
        name = "index.html",
        context = {
            "is_logged_in": is_logged_in
        }
    )

@app.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    is_logged_in = True
    return templates.TemplateResponse(
        request = request,
        name = "login.html",
        context = {
            "is_logged_in": is_logged_in
        }
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8080, reload=True)

