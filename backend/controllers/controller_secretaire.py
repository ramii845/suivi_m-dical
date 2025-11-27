from fastapi import APIRouter, HTTPException
from models.secretaire import Secretaire
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from config import MONGO_URI, MONGO_DB
import bcrypt

secretaire_router = APIRouter()
client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB]

def get_objectid(id: str):
    try:
        return ObjectId(id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")


@secretaire_router.post("/add")
async def add_secretaire(secretaire: Secretaire):

    # 🔒 Hash du mot de passe
    hashed = bcrypt.hashpw(secretaire.motdepasse.encode("utf-8"), bcrypt.gensalt())
    secretaire.motdepasse = hashed.decode("utf-8")

    result = await db.secretaires.insert_one(secretaire.dict())
    return {"id": str(result.inserted_id), "message": "Secrétaire ajoutée"}


@secretaire_router.get("/all")
async def get_all_secretaires():
    secretaires = await db.secretaires.find().to_list(200)
    for s in secretaires:
        s["id"] = str(s["_id"])
        del s["_id"]
    return {"status_code": 200, "secretaires": secretaires}


@secretaire_router.get("/{id}")
async def get_secretaire_by_id(id: str):
    secretaire = await db.secretaires.find_one({"_id": get_objectid(id)})
    if not secretaire:
        raise HTTPException(status_code=404, detail="Secrétaire non trouvée")
    secretaire["id"] = str(secretaire["_id"])
    del secretaire["_id"]
    return secretaire


@secretaire_router.put("/{id}")
async def update_secretaire(id: str, secretaire: Secretaire):

    # Si un mot de passe est fourni → hash avant update
    if secretaire.motdepasse:
        hashed = bcrypt.hashpw(secretaire.motdepasse.encode("utf-8"), bcrypt.gensalt())
        secretaire.motdepasse = hashed.decode("utf-8")

    result = await db.secretaires.update_one(
        {"_id": get_objectid(id)},
        {"$set": secretaire.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Secrétaire non trouvée")
    return {"message": "Secrétaire mise à jour"}


@secretaire_router.delete("/{id}")
async def delete_secretaire(id: str):
    result = await db.secretaires.delete_one({"_id": get_objectid(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Secrétaire non trouvée")
    return {"message": "Secrétaire supprimée"}
