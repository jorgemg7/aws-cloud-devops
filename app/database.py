import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL")

engine = None

for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        connection = engine.connect()
        connection.close()
        print("Conectado a la DB ✅")
        break
    except Exception as e:
        print("DB no lista, reintentando...", e)
        time.sleep(2)

if engine is None:
    print("No se pudo conectar a la DB ❌")
else:
    SessionLocal = sessionmaker(bind=engine)
