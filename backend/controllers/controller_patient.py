from fastapi import APIRouter, HTTPException
from models.patient import Patient
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from fastapi.responses import JSONResponse
from config import MONGO_URI, MONGO_DB

patient_router = APIRouter()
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
@patient_router.post("/add")
async def add_patient(patient: Patient):
    data = patient.dict()
    result = await db.patients.insert_one(data)
    return {"id": str(result.inserted_id), "message": "Patient ajouté avec succès"}

# -------------------------
#         GET ALL
# -------------------------
@patient_router.get("/all")
async def get_all_patients():
    patients = await db.patients.find().to_list(200)
    for p in patients:
        p["id"] = str(p["_id"])
        del p["_id"]
    return {"status_code": 200, "patients": patients}

# -------------------------
#         GET BY ID
# -------------------------
@patient_router.get("/{id}")
async def get_patient_by_id(id: str):
    patient = await db.patients.find_one({"_id": get_objectid(id)})
    if not patient:
        raise HTTPException(status_code=404, detail="Patient non trouvé")
    patient["id"] = str(patient["_id"])
    del patient["_id"]
    return patient

# -------------------------
#         UPDATE
# -------------------------
@patient_router.put("/{id}")
async def update_patient(id: str, patient: Patient):
    result = await db.patients.update_one(
        {"_id": get_objectid(id)},
        {"$set": patient.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Patient non trouvé")
    return {"message": "Patient mis à jour avec succès"}

# -------------------------
#         DELETE
# -------------------------
@patient_router.delete("/{id}")
async def delete_patient(id: str):
    result = await db.patients.delete_one({"_id": get_objectid(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Patient non trouvé")
    return {"message": "Patient supprimé avec succès"}
