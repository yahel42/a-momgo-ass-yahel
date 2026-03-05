import uvicorn
from fastapi import FastAPI
from src.routers import crud

app = FastAPI()
app.include_router(crud.router)

if __name__ == '__main__':
    uvicorn.run("app", host="localhost", port=8000, reload=True)
