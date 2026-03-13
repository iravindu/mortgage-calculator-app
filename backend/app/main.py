from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import mortgage

app = FastAPI(title="Mortgage Calculator API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://your-frontend-domain.vercel.app",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(mortgage.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Mortgage Calculator API is running"}