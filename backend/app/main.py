from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import datasets, evaluation, health, knowledge, qa, rules, training
from app.core.config import get_settings
from app.core.logger import configure_logging
from app.db.base import init_db

settings = get_settings()
configure_logging(settings.log_level)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="面向强基计划垂直场景的 RL-RAG Workflow 后端服务。",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["health"])
app.include_router(knowledge.router, prefix="/knowledge", tags=["knowledge"])
app.include_router(rules.router, prefix="/rules", tags=["rules"])
app.include_router(qa.router, prefix="/qa", tags=["qa"])
app.include_router(datasets.router, prefix="/datasets", tags=["datasets"])
app.include_router(training.router, prefix="/training", tags=["training"])
app.include_router(evaluation.router, prefix="/evaluation", tags=["evaluation"])


@app.on_event("startup")
def on_startup() -> None:
    """Create local database tables on service startup."""
    init_db()
