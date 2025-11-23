from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware

# 🔵 Import des controllers
from controllers.controller_patient import patient_router
from controllers.controller_medecin import medecin_router
from controllers.controller_secretaire import secretaire_router
from controllers.auth_controller import auth_router

# Pour PDF et email si nécessaire
from fpdf import FPDF
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pydantic import BaseModel, EmailStr
from typing import Dict

# 🔵 Création de l'application FastAPI
app = FastAPI(title="Backend FastAPI Suivi Médical", version="1.0.0")

# 🔵 CORS pour React Vite
origins = [
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔵 Inclusion des routers
app.include_router(patient_router, prefix="/patients", tags=["Patients"])
app.include_router(medecin_router, prefix="/medecins", tags=["Médecins"])
app.include_router(secretaire_router, prefix="/secretaires", tags=["Secrétaires"])
app.include_router(auth_router, prefix="/auth", tags=["Auth"])


# 🔵 Route d'accueil
@app.get("/")
async def root():
    return {"message": "Backend FastAPI Suivi Médical connecté à MongoDB avec succès 🚀"}
