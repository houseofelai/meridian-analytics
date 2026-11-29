from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .db import SessionLocal
from .routers import accounts, dashboard, exports, fx, ingest, transactions
from .seed import seed


@asynccontextmanager
async def lifespan(_app: FastAPI):
    with SessionLocal() as db:
        seed(db)
    yield


app = FastAPI(title="Meridian Analytics API", version="0.1.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(accounts.router)
app.include_router(dashboard.router)
app.include_router(transactions.router)
app.include_router(exports.router)
app.include_router(ingest.router)
app.include_router(fx.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
