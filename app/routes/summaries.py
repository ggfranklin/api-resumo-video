from fastapi import APIRouter

router = APIRouter()

@router.post("/summaries")
def create_summary():
    return {"message": "Summary created successfully"}