
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="RAVI AI STUDIO",
    description="Independent AI platform backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "project": "RAVI AI STUDIO",
        "status": "Backend ready",
        "message": "Welcome to RAVI AI STUDIO"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "backend": "RAVI AI STUDIO"
    }
