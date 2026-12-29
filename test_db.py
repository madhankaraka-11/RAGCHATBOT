from app.core.database import engine
try:
    with engine.connect() as connection:
        print("database connect sucessfully!")
except Exception as e:
    print("database failed",e)