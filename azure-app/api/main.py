import os
import uuid
from contextlib import asynccontextmanager

from azure.cosmos.aio import CosmosClient
from azure.identity.aio import DefaultAzureCredential
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict


class ItemIn(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Locally: `az login` credentials. In Azure: the App Service managed identity.
    credential = DefaultAzureCredential()
    client = CosmosClient(os.environ["COSMOS_ENDPOINT"], credential=credential)
    db = client.get_database_client(os.environ.get("COSMOS_DATABASE", "appdb"))
    app.state.items = db.get_container_client("items")
    yield
    await client.close()
    await credential.close()


app = FastAPI(title="Items API", lifespan=lifespan)

origins = [o for o in os.environ.get("CORS_ALLOWED_ORIGINS", "").split(",") if o]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins or ["http://localhost:5173", "http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/api/items")
async def list_items(request: Request):
    return [i async for i in request.app.state.items.query_items("SELECT * FROM c")]


@app.post("/api/items", status_code=201)
async def create_item(item: ItemIn, request: Request):
    doc = {"id": str(uuid.uuid4()), **item.model_dump()}
    return await request.app.state.items.create_item(doc)
