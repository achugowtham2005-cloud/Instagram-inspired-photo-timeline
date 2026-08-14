from database import SessionLocal
from models import Photo,Profile,User
from models import Base
from database import engine
from fastapi import FastAPI, UploadFile, File, Form, Request
from starlette.middleware.sessions import SessionMiddleware
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from datetime import datetime
import shutil
import os

app = FastAPI()

app.add_middleware(
    SessionMiddleware,
    secret_key="mysecretkey"
)

Base.metadata.create_all(bind=engine)



UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

db = SessionLocal()

photos = db.query(Photo).all()

db.close()

@app.get("/register")
def register_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="register.html"
    )
    
@app.post("/register")
async def register(
    username: str = Form(...),
    password: str = Form(...)
):

    db = SessionLocal()

    user = User(
        username=username,
        password=password
        )
    db.add(user)
    db.commit()
    profile = Profile(
    username=username.strip(),
    profile_image=""
)
    db.add(profile)
    db.commit()
    db.close()
    return RedirectResponse(
        "/login",
        status_code=303
        )
    
@app.get("/login")
def login_page(request: Request):
    
    request.session.clear()

    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )
    
@app.post("/login")
async def login(
    request:Request,
    username: str = Form(...),
    password: str = Form(...)
):

    db = SessionLocal()

    user = db.query(User).filter(
        User.username == username,
        User.password == password
    ).first()

    db.close()

    if user:
        request.session["username"] = username
        return RedirectResponse(
            "/timeline",
            status_code=303
            )

    return RedirectResponse(
        "/login",
        status_code=303
    )
    
@app.get("/logout")
def logout(request: Request):

    request.session.clear()

    return RedirectResponse(
        "/login",
        status_code=303
    )
    
@app.get("/timeline")
def timeline(request: Request):

    if "username" not in request.session:

        return RedirectResponse(
            "/login",
            status_code=303
        )

    db = SessionLocal()

    photos = db.query(Photo).all()

    username = request.session.get("username")

    profile = db.query(Profile).filter(
    Profile.username == username.strip()).first()
    if not profile:
        profile = Profile(username=username,profile_image="")
        db.add(profile)
        db.commit()
        db.refresh(profile)

    db.close()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "photos": photos,
            "profile": profile
        }
    )


@app.get("/")
def root(request: Request):
    return RedirectResponse("/login", status_code=303)


@app.post("/upload")
async def upload_photo(
    file: UploadFile = File(...),
    year: int = Form(...),
    month: int = Form(...)
):

    filepath = f"{UPLOAD_DIR}/{file.filename}"

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db = SessionLocal()
    new_photo = Photo(
        image_url=filepath,
        year=year,
        month=month
        )
    db.add(new_photo)
    db.commit()
    db.close()
    return RedirectResponse("/timeline", status_code=303)

@app.post("/upload-profile")
async def upload_profile_picture(
    request: Request,
    file: UploadFile = File(...)
):

    filepath = f"{UPLOAD_DIR}/{file.filename}"

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    db = SessionLocal()
    username = request.session.get("username")
    profile = db.query(Profile).filter(
    Profile.username == username).first()
    if profile:
        profile.profile_image = filepath
        db.commit()
        db.close()
        return RedirectResponse("/timeline", status_code=303)

@app.post("/delete-profile")
def delete_profile(request: Request):

    db = SessionLocal()

    username = request.session.get("username")
    profile = db.query(Profile).filter(
    Profile.username == username).first()
    if profile:
        profile.profile_image = ""
        db.commit()
        db.close()
        return RedirectResponse("/timeline", status_code=303)

@app.post("/search")
async def search(
    request: Request,
    year: int = Form(...),
    month: int = Form(...)
):

    db = SessionLocal()

    filtered = db.query(Photo).filter(
        Photo.year == year,
        Photo.month == month
    ).all()

    username = request.session.get("username")
    profile = db.query(Profile).filter(
    Profile.username == username).first()
    if not profile:
        profile = Profile(username=username,profile_image="")
        db.close()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "photos": filtered,
            "profile": profile
        }
    )