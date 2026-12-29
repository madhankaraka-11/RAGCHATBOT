from fastapi import APIRouter
router =APIRouter()
@router.get("/")
def home():
    return{
        "message":"welcome to chartbot "
    }


@router.get("/health")
def health_check():
    return{
        "message":"health condation good"
    }