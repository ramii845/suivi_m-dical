from fastapi import APIRouter, HTTPException
from models.auth import UserAuth, UserLogin
from motor.motor_asyncio import AsyncIOMotorClient
from passlib.context import CryptContext
import jwt, datetime
from config import MONGO_URI, MONGO_DB, SECRET_KEY

auth_router = APIRouter()
client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB]
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

# ------------------------- SIGNUP -------------------------
@auth_router.post("/signup")
async def signup(user: UserAuth):
    # Par défaut, si role non spécifié
    role = user.role or "secretaire"
    collection = db[role + "s"]  # "medecins" ou "secretaires"
    
    # Vérifie email ou téléphone
    query = {}
    if user.email:
        query["email"] = user.email
    elif user.telephone:
        query["telephone"] = user.telephone

    existing = await collection.find_one(query)
    if existing:
        raise HTTPException(status_code=400, detail=f"{role.capitalize()} déjà existant")
    
    user_data = user.dict()
    user_data["motdepasse"] = hash_password(user.motdepasse)
    result = await collection.insert_one(user_data)
    return {"id": str(result.inserted_id), "message": f"{role.capitalize()} créé avec succès"}

# ------------------------- LOGIN -------------------------
@auth_router.post("/login")
async def login(user: UserLogin):
    query = {}
    if user.email:
        query["email"] = user.email
    elif user.telephone:
        query["telephone"] = user.telephone
    else:
        raise HTTPException(status_code=400, detail="Email ou téléphone requis")
    
    for role in ["medecins", "secretaires"]:
        existing = await db[role].find_one(query)
        if existing:
            if verify_password(user.motdepasse, existing["motdepasse"]):
                token = jwt.encode(
                    {
                        "user_id": str(existing["_id"]),
                        "role": role[:-1],
                        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=4)
                    },
                    SECRET_KEY,
                    algorithm="HS256"
                )
                return {"token": token, "role": role[:-1], "message": "Connexion réussie"}
            else:
                raise HTTPException(status_code=400, detail="Mot de passe incorrect")
    
    raise HTTPException(status_code=404, detail="Utilisateur non trouvé")