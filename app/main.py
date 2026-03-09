from fastapi import FastAPI
from app.model_loader import load_model
from fastapi import File, UploadFile
from app.utils import preprocess_image
import numpy as np

app = FastAPI()

model = None

@app.on_event("startup")
def startup_event():
    global model
    model = load_model()
    print("API lista para predicciones")

@app.get("/")
def home():
    return {"message": "API del modelo DenseNet funcionando"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    contents = await file.read()

    img = preprocess_image(contents)

    prediction = model.predict(img)

    print(prediction)

    prob = float(prediction[0][0])

    clase = 1 if prob >= 0.5 else 0

    if clase == 1:
        resultado = "Sospechoso"
    else:
        resultado = "Normal"

    return {
        "probabilidad": prob,
        "clase": clase,
        "resultado": resultado
    }