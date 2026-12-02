from fastapi import APIRouter,File,HTTPException,status,UploadFile

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    if not content:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="File is empty")
    file_type = [".pdf",".jpeg",".png",".jpg"]
    filename = file.filename.lower()
    if not filename.endswith(tuple(file_type)):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid file type. Only PDF, JPEG, PNG, and JPG files are allowed.")
    
    return {"filename": file.filename,"message":"file uploaded successfully"}


   

   