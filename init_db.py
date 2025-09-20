import os
from dotenv import load_dotenv
import sqlcipher3

load_dotenv()
DB_KEY = os.getenv("DB_KEY")
if not DB_KEY:
    raise SystemExit("❌ Error: define DB_KEY en .env antes de ejecutar init_db.py")

# Conexión encriptada
conn = sqlcipher3.connect("aavv_isla_plana.sqlite")
conn.execute(f"PRAGMA key = '{DB_KEY}';")

# ------------------------------
# Crear tablas
# ------------------------------
conn.execute("""
CREATE TABLE IF NOT EXISTS codigos_postales (
    Id INTEGER PRIMARY KEY AUTOINCREMENT,
    CODIGO TEXT
);
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS forma_pago (
    Id INTEGER PRIMARY KEY AUTOINCREMENT,
    FORMA_PAGO TEXT
);
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS socios (
  Id INTEGER PRIMARY KEY,
  NUMERO_SOCIO INTEGER,
  NOMBRE TEXT,
  APELLIDOS TEXT,
  DNI TEXT,
  DIRECCION TEXT,
  POBLACION TEXT,
  CODIGO_POSTAL INTEGER,
  TELEFONO TEXT,
  FORMA_PAGP INTEGER,
  FECHA_ALTA TEXT,
  FECHA_BAJA TEXT,
  email TEXT,
  EN_ALTA INTEGER DEFAULT 1,
  FOREIGN KEY (CODIGO_POSTAL) REFERENCES codigos_postales(Id),
  FOREIGN KEY (FORMA_PAGP) REFERENCES forma_pago(Id)
);
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS pagos (
  Id INTEGER PRIMARY KEY,
  FECHA TEXT,
  IMPORTE REAL,
  ID_NUMERO_SOCIO INTEGER,
  FOREIGN KEY (ID_NUMERO_SOCIO) REFERENCES socios(Id)
);
""")

conn.execute("""
CREATE TABLE IF NOT EXISTS cuentas_bancarias (
  Id INTEGER PRIMARY KEY,
  ID_NUMERO_SOCIO INTEGER,
  CCC TEXT,
  FOREIGN KEY (ID_NUMERO_SOCIO) REFERENCES socios(Id)
);
""")

# ------------------------------
# Insertar datos de prueba
# ------------------------------

# Codigos postales de ejemplo
codigos = [("28001",), ("28002",), ("28003",)]
conn.executemany("INSERT INTO codigos_postales (CODIGO) VALUES (?)", codigos)

# Formas de pago de ejemplo
formas = [("Efectivo",), ("Transferencia",), ("Tarjeta",)]
conn.executemany("INSERT INTO forma_pago (FORMA_PAGO) VALUES (?)", formas)

# Socio de prueba
conn.execute("""
INSERT INTO socios (
    NUMERO_SOCIO, NOMBRE, APELLIDOS, DNI, DIRECCION, POBLACION,
    CODIGO_POSTAL, TELEFONO, FORMA_PAGP, FECHA_ALTA, EN_ALTA
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", (1, "Ana", "Pérez", "12345678A", "Calle Falsa 123", "Madrid", 1, "600123456", 1, "2025-01-01", 1))

# Pago de ejemplo
conn.execute("""
INSERT INTO pagos (FECHA, IMPORTE, ID_NUMERO_SOCIO)
VALUES (?, ?, ?)
""", ("2025-09-20", 50.0, 1))

# Cuenta bancaria de ejemplo
conn.execute("""
INSERT INTO cuentas_bancarias (ID_NUMERO_SOCIO, CCC)
VALUES (?, ?)
""", (1, "ES1234567890123456789012"))

conn.commit()
conn.close()

print("✅ Base de datos encriptada creada con datos de prueba: aavv_isla_plana.sqlite")

