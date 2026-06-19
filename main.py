from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine

from app.api import(
    architecture_router,
    component_router,
    connection_router,
    analysis_router
)


app = FastAPI(
    title="System Design Playground",
    version="1.0.0"
)

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(architecture_router)
app.include_router(component_router)
app.include_router(connection_router)
app.include_router(analysis_router)

@app.get("/")
def health_check():
    return {"message": "System Design Playground API"}