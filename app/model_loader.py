import tensorflow as tf

MODEL_PATH = "model/densenet.keras"

model = None

def load_model():
    global model
    if model is None:
        model = tf.keras.models.load_model(MODEL_PATH)
        print("Modelo cargado correctamente")
    return model