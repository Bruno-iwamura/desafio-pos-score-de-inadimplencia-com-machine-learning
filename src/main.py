from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

#Carrega o modelo e as features

modelo = joblib.load("src/modelo_xgb.joblib")
features = joblib.load("src/features_xgb.joblib")

THRESHOLD = 0.30

app = FastAPI(
    title="PayFlow Credit Risk API",
    description="API de predição de risco de crédito",
    version="1.0.0"
)

class ClienteInput(BaseModel):
    dados: dict

class PredictionOutput(BaseModel):
    probabilidade_default: float
    decisao: str
    risco: str

@app.get("/")
def health_check():
    return {"status":"ok","modelo": "XGBoost", "threshold": THRESHOLD}

@app.post("/predict", response_model=PredictionOutput)
def predict(input: ClienteInput):
    #Cria dataframe com as features na ordem correta
    df = pd.DataFrame([input.dados])

    #garante que todas features existam - preenche ausentes com 0

    for feat in features:
        if feat not in df.columns:
            df[feat] = 0
        
    df = df[features]

    #Predição

    proba = modelo.predict_proba(df)[0][1]
    decisao = "NEGAR" if proba >= THRESHOLD else "APROVAR"

    if proba < 0.15:
        risco = "BAIXO"
    elif proba < 0.30:
        risco = "MÉDIO"
    elif proba < 0.50:
        risco = "ALTO"
    else:
        risco = "MUITO ALTO"
    
    return PredictionOutput(
        probabilidade_default=round(float(proba), 4),
        decisao=decisao,
        risco=risco
    )