# Pasos para levantar el proyecto

1. Crear entorno `python -m venv venv`
2. Activar entorno en windwos `venv\Scripts\activate` en Linux / Mac `source venv/bin/activate`
3. Instalar librerias `pip install fastapi uvicorn tensorflow pillow numpy python-multipart`
4. Verificar instalación `pip list`
5. Correr aplicación `uvicorn app.main:app --reload`
6. Ver endpoints actuales `http://127.0.0.1:8000/docs`
6. 
