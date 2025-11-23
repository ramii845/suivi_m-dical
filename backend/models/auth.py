from pydantic import BaseModel, EmailStr
from typing import Optional

class UserAuth(BaseModel):
    nom: str
    prenom: str
    email: Optional[EmailStr] = ""
    telephone: Optional[str] = ""
    role: str = "secretaire"  # par défaut
    motdepasse: str

class UserLogin(BaseModel):
    email: Optional[EmailStr] = ""
    motdepasse: str
