import asyncio
import sys

from fastapi import FastAPI, Form, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import Base, SessionLocal, engine
from app.models import Post
from app.services.resolver import resolve_facebook_url

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

Base.metadata.create_all(bind=engine)

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")


@app.get("/")
async def home(request: Request):
    db: Session = SessionLocal()

    try:
        posts = db.query(Post).order_by(Post.id.desc()).all()
        return templates.TemplateResponse(request, "index.html", {"posts": posts})
    finally:
        db.close()


@app.post("/resolve")
async def resolve(request: Request, url: str = Form(...)):
    db: Session = SessionLocal()

    try:
        result = await resolve_facebook_url(url)

        post = Post(
            input_url=result["input_url"],
            resolved_url=result["resolved_url"],
            content_type=result["content_type"],
            title=result["title"],
            summary=result["summary"],
        )

        db.add(post)
        db.commit()

        posts = db.query(Post).order_by(Post.id.desc()).all()
        return templates.TemplateResponse(request, "index.html", {"posts": posts})
    finally:
        db.close()
