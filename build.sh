#!/bin/bash
# Automatización de Infraestructura Contenerizada

echo "[+] Paso 1: Generando Dockerfile de forma automática..."
cat << 'DOCKER' > Dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --progress-bar off -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
DOCKER

echo "[+] Paso 2: Compilando la imagen Docker 'scouting-app'..."
docker build -t scouting-app .

echo "[+] Paso 3: Limpiando ejecuciones de contenedores anteriores..."
docker stop samplerunning 2>/dev/null || true
docker rm samplerunning 2>/dev/null || true

echo "[+] Paso 4: Desplegando contenedor activo..."
# Aquí le inyectamos de forma segura la variable que exportamos en el Paso 1
docker run --name samplerunning -e API_KEY_PROYECTO scouting-app
