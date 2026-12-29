from fastapi import APIRouter,HTTPException
from pydantic import BaseModel
from app.models.chat import Chat
from app.services.retrieval_service import serach_document
from app.services.llm_service import generate_answer
from sqlalchemy.orm import Session
from fastapi import Depends
from app.core.database import get_db
from sqlalchemy import desc


router=APIRouter(prefix="/chat",tags=["chat"])

class chatRequest(BaseModel):
    question:str

@router.post("/ask")
def ask_questions(data:chatRequest,db:Session=Depends(get_db)):
    try:
        result=serach_document(data.question)
        document=result["documents"][0]
        if not document:
            raise HTTPException(status_code=404,detail="No documents found!")
        context="\n".join(document)
        answer=generate_answer(data.question,context)


        new_chat=Chat(
            question=data.question,
            answer=answer
        )
        db.add(new_chat)
        db.commit()
        db.refresh(new_chat)
        return{
            "id":new_chat.id,
            "question":data.question,
            "answer":answer,
            "message":"chat saved sucessfully!"
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))
@router.get("/history")

    
def get_chat_history(db:Session=Depends(get_db)):
    chats=(
        db.query(Chat)
        .order_by(desc(Chat.created_at))
        .all()
    )
    return[
    {
        "id":chat.id,
        "question":chat.question,
        "answer":chat.answer,
        "created_at":chat.created_at

    }
    for chat in chats

    ]



@router.delete("/history/{chat_id}")
def delete_chat_history(
    chat_id: int,
    db: Session = Depends(get_db)
):
    chat = db.query(Chat).filter(Chat.id == chat_id).first()

    if not chat:
        raise HTTPException(
            status_code=404,
            detail="Chat not found!"
        )

    db.delete(chat)
    db.commit()

    return {
        "message": "Chat deleted successfully!",
        "id": chat_id
    }