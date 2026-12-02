from fastapi import APIRouter
router = APIRouter()

@router.post("/query")
async def query_data(question: str):
        return { "question": question}

