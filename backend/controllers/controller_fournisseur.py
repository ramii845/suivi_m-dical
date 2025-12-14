from fastapi import APIRouter, HTTPException
from models.fournisseur import Fournisseur
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from config import MONGO_URI, MONGO_DB

fournisseur_router = APIRouter()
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
@fournisseur_router.post("/add")
async def add_fournisseur(fournisseur: Fournisseur):
    result = await db.fournisseurs.insert_one(fournisseur.dict())
    return {"id": str(result.inserted_id), "message": "Fournisseur ajouté"}

# -------------------------
#         GET ALL
# -------------------------
@fournisseur_router.get("/all")
async def get_all_fournisseurs():
    fournisseurs = await db.fournisseurs.find().to_list(200)
    for f in fournisseurs:
        f["id"] = str(f["_id"])
        del f["_id"]
    return {"status_code": 200, "fournisseurs": fournisseurs}

# -------------------------
#         GET BY ID
# -------------------------
@fournisseur_router.get("/{id}")
async def get_fournisseur_by_id(id: str):
    fournisseur = await db.fournisseurs.find_one({"_id": get_objectid(id)})
    if not fournisseur:
        raise HTTPException(status_code=404, detail="Fournisseur non trouvé")
    fournisseur["id"] = str(fournisseur["_id"])
    del fournisseur["_id"]
    return fournisseur

# -------------------------
#         UPDATE
# -------------------------
@fournisseur_router.put("/{id}")
async def update_fournisseur(id: str, fournisseur: Fournisseur):
    result = await db.fournisseurs.update_one(
        {"_id": get_objectid(id)},
        {"$set": fournisseur.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Fournisseur non trouvé")
    return {"message": "Fournisseur mis à jour"}

# -------------------------
#         DELETE
# -------------------------
@fournisseur_router.delete("/{id}")
async def delete_fournisseur(id: str):
    result = await db.fournisseurs.delete_one({"_id": get_objectid(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Fournisseur non trouvé")
    return {"message": "Fournisseur supprimé"}
