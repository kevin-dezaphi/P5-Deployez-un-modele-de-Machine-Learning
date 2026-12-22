from fastapi import FastAPI
from fastapi.responses import JSONResponse

from .ml import MODEL_VERSION, model_energy, model_gas_emission, predict_value
from .schemas import BuildingData, PredictionResponse

app = FastAPI()


@app.get("/health")
def health_check():
    return JSONResponse(content={"status": "healthy"}, status_code=200)


@app.post("/predict/energy")
def predict_energy_use(data: BuildingData) -> PredictionResponse:
    value = predict_value(data, model_energy)
    return PredictionResponse(value=value, unit="kBtu", model_version=MODEL_VERSION)


@app.post("/predict/emission")
def predict_greenhouse_gas_emission(data: BuildingData) -> PredictionResponse:
    value = predict_value(data, model_gas_emission)
    return PredictionResponse(value=value, unit="tCO2e", model_version=MODEL_VERSION)
