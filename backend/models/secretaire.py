from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date
class Secretaire(BaseModel):
    nom: str
    prenom: str
    telephone: Optional[str] = None
    email: Optional[EmailStr] = None
