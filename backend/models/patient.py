from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class Patient(BaseModel):
    nom: str
    prenom: str
    date_naissance: Optional[date] = None
    sexe: Optional[str] = None
    telephone: Optional[str] = None
    email: Optional[EmailStr] = None
    adresse: Optional[str] = None
    securite_sociale: Optional[str] = None
