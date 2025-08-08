from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import auth, projects, takeoffs, files
from .config.settings import settings

app = FastAPI(title="Homecare Heroes Take-Off API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(files.router, prefix="/files", tags=["files"])
app.include_router(takeoffs.router, prefix="/takeoffs", tags=["takeoffs"])

@app.get("/health")
def health():
    return {"status": "ok"}
