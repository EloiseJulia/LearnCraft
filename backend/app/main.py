from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.database import engine
from app.models import user # Import base models
import importlib
import os

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        openapi_url=f"{settings.API_V1_STR}/openapi.json"
    )

    # Set all CORS enabled origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # 
    # Include core auth router
    from app.api import auth as auth_router
    app.include_router(auth_router.router, prefix="/api/v1", tags=["auth"])

    # Load plugins
    load_plugins(app)
    
    return app

def load_plugins(app: FastAPI):
    plugins_dir = "app/plugins"
    for plugin_name in os.listdir(plugins_dir):
        plugin_path = os.path.join(plugins_dir, plugin_name)
        if os.path.isdir(plugin_path) and "__init__.py" in os.listdir(plugin_path):
            try:
                # Import plugin router
                router_module = importlib.import_module(f"app.plugins.{plugin_name}.api")
                app.include_router(router_module.router, prefix=settings.API_V1_STR, tags=[plugin_name])
                print(f"Successfully loaded plugin: {plugin_name}")
            except ImportError as e:
                print(f"Error loading plugin {plugin_name}: {e}")


app = create_app()

@app.on_event("startup")
def on_startup():
    # This is where you could create DB tables if not using Alembic
    # Base.metadata.create_all(bind=engine)
    from app.core.database import Base, engine
    Base.metadata.create_all(bind=engine)
    pass

@app.get("/")
def read_root():
    return {"message": "Welcome to LearnCraft API"}
