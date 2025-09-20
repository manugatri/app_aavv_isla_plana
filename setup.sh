#!/bin/bash
# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

# Crear .env si no existe
if [ ! -f ".env" ]; then
  cp .env.example .env
  echo "⚠️ Cambia .env y pon tu clave real"
fi

# Crear base de datos encriptada con datos de prueba
python init_db.py

echo "✅ Setup completado. Activar entorno: source venv/bin/activate"

