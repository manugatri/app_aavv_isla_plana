@echo off
:: Crear entorno virtual
python -m venv venv

:: Activar entorno
call venv\Scripts\activate

:: Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt

:: Crear .env si no existe
if not exist ".env" (
    copy .env.example .env
    echo ⚠️ Cambia .env y pon tu clave real
)

:: Crear base de datos encriptada con datos de prueba
python init_db.py

echo ✅ Setup completado. Activar entorno: venv\Scripts\activate
pause

