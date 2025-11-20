import os
from fastapi import FastAPI, File, UploadFile, HTTPException, Request
from fastapi.responses import JSONResponse, FileResponse
from datetime import datetime
import uuid

app = FastAPI(
    title="File Server",
    description="A file server that accepts uploads from device B and returns file URLs",
    version="1.0.0"
)

# Directory to store uploaded files
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def read_root():
    return {"message": "File Server is running!"}

@app.post("/upload")
async def upload_file(request: Request, file: UploadFile = File(...)):
    """
    Upload a file from device B and get back a URL to access it
    """
    try:
        # Generate a unique filename
        file_extension = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # Save the uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Generate the URL for the uploaded file using request information
        file_url = f"{request.base_url}files/{unique_filename}"
        
        return JSONResponse(
            status_code=200,
            content={
                "filename": unique_filename,
                "original_filename": file.filename,
                "file_url": file_url,
                "message": "File uploaded successfully"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.get("/files/{filename}")
async def download_file(filename: str):
    """
    Download a file by its filename
    """
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(
        path=file_path,
        filename=filename,
        media_type='application/octet-stream'
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
