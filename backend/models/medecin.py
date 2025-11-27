from pydantic import BaseModel, EmailStr
from typing import Optional

class Medecin(BaseModel):
    nom: str
    prenom: str
    specialite: Optional[str] = None
    telephone: Optional[str] = None
    email: Optional[EmailStr] = None
    motdepasse: str
