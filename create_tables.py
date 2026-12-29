from app.models.document import Document
from app.core.database import engine,Base
from app.models.chat import Chat
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")