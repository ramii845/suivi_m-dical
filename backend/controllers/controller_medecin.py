from fastapi import APIRouter, HTTPException
from models.medecin import Medecin
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from config import MONGO_URI, MONGO_DB
import bcrypt

medecin_router = APIRouter()
client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB]

def get_objectid(id: str):
    try:
        return ObjectId(id)
    except:
        raise HTTPException(status_code=400, detail="Invalid ID format")


# -------------------------
#         ADD
# -------------------------
@medecin_router.post("/add")
async def add_medecin(medecin: Medecin):

    # 🔒 Hash du mot de passe
    hashed = bcrypt.hashpw(medecin.motdepasse.encode("utf-8"), bcrypt.gensalt())
    medecin.motdepasse = hashed.decode("utf-8")

    result = await db.medecins.insert_one(medecin.dict())
    return {"id": str(result.inserted_id), "message": "Médecin ajouté"}


# -------------------------
#         GET ALL
# -------------------------
@medecin_router.get("/all")
async def get_all_medecins():
    medecins = await db.medecins.find().to_list(200)
    for m in medecins:
        m["id"] = str(m["_id"])
        del m["_id"]
    return {"status_code": 200, "medecins": medecins}


# -------------------------
#         GET BY ID
# -------------------------
@medecin_router.get("/{id}")
async def get_medecin_by_id(id: str):
    medecin = await db.medecins.find_one({"_id": get_objectid(id)})
    if not medecin:
        raise HTTPException(status_code=404, detail="Médecin non trouvé")
    medecin["id"] = str(medecin["_id"])
    del medecin["_id"]
    return medecin


# -------------------------
#         UPDATE
# -------------------------
@medecin_router.put("/{id}")
async def update_medecin(id: str, medecin: Medecin):

    # Si un nouveau mot de passe est fourni → hash
    if medecin.motdepasse:
        hashed = bcrypt.hashpw(medecin.motdepasse.encode("utf-8"), bcrypt.gensalt())
        medecin.motdepasse = hashed.decode("utf-8")

    result = await db.medecins.update_one(
        {"_id": get_objectid(id)},
        {"$set": medecin.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Médecin non trouvé")

    return {"message": "Médecin mis à jour"}


# -------------------------
#         DELETE
# -------------------------
@medecin_router.delete("/{id}")
async def delete_medecin(id: str):
    result = await db.medecins.delete_one({"_id": get_objectid(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Médecin non trouvé")
    return {"message": "Médecin supprimé"}
