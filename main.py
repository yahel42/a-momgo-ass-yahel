import uvicorn
from fastapi import FastAPI

from src.oparation import crud_router

app = FastAPI()
app.include_router(crud_router.router)

if __name__ == '__main__':
    uvicorn.run(app, host="localhost", port=8000)
