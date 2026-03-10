from fastapi import FastAPI

from database import Base, engine
import models

from routers import category, document, search_log

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Knowledge API")

app.include_router(category.router)
app.include_router(document.router)
app.include_router(search_log.router)


@app.get("/")
def root():
    return {"message": "Knowledge API running"}