from fastapi import FastAPI, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

app = FastAPI()


# Retrieve all files located within a folder named static
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/imgs", StaticFiles(directory="imgs"), name="imgs")
app.mount("/Sounds", StaticFiles(directory="Sounds"), name="Sounds")

# Retrieve all files located within a folder named templates
templates = Jinja2Templates(directory="tepmlates")


# ----------------------------
# ----------- Home -----------
# ----------------------------
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(request=request, name="index.html")


# ----------------------------
# --------- Pomodoro ---------
# ----------------------------
@app.get("/Pomodoro", response_class=HTMLResponse)
def Pomodoro(request: Request):
    return templates.TemplateResponse(request=request, name="pomodoro.html")


# ----------------------------
# --------- About Pomodoro Timer ---------
# ----------------------------
@app.get("/About", response_class=HTMLResponse)
def Pomodoro(request: Request):
    return templates.TemplateResponse(request=request, name="about.html")
