from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.routes import router
from app.database import Base, engine
from app import data

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router)

@app.get("/",include_in_schema=False)
def show_frontend():
    return FileResponse("index.html")


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
    
