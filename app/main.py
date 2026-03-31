from fastapi import FastAPI
from api import chat, ingest

app = FastAPI()

app.include_router(chat.router)
app.include_router(ingest.router)