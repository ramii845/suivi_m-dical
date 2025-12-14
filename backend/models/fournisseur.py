from pydantic import BaseModel, EmailStr
from typing import Optional

class Fournisseur(BaseModel):
    nom: str
    prenom: str
    email: Optional[EmailStr] = None
    telephone: Optional[str] = None
    societe: Optional[str] = None  # si tu veux ajouter le nom de la société
