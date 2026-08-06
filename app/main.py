from fastapi import FastAPI
from .auth import router as auth_router
from .tasks import router as task_router

app = FastAPI(title="MVP Task Manager", version="1.0.0")

app.include_router(auth_router, prefix="/api/v1", tags=["Auth"])
app.include_router(task_router, prefix="/api/v1", tags=["Tasks"])


@app.get("/health")
def health():
    return {"status": "ok"}
