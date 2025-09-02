from fastapi import FastAPI
from .api.v1.routes_produtos import router as produtos_router
from .api.v1.routes_comandas import router as comandas_router
from .api.v1.routes_vendas import router as vendas_router
def create_app() -> FastAPI:
    app = FastAPI(title="GereKi API", version="0.1.0")
    app.include_router(produtos_router, prefix="/api/v1")
    app.include_router(comandas_router, prefix="/api/v1")
    app.include_router(vendas_router, prefix="/api/v1")
    return app
app = create_app()
