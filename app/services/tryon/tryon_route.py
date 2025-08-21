from fastapi import APIRouter, File, UploadFile, Form, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import os
import uuid
from typing import Optional

from .tryon_service import VirtualTryOnService
from .tryon_schema import TryOnRequest, TryOnResponse, ClothingRegion
from ..utils.image_utils import validate_image_format

router = APIRouter(prefix="/api/tryon", tags=["Virtual Try-On"])

# Initialize the service
tryon_service = VirtualTryOnService()

# Upload directory
UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=dict)
async def upload_image(file: UploadFile = File(...)):
    """
    Upload an image for virtual try-on
    """
    try:
        # Validate file type
        if not file.content_type.startswith('image/'):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Generate unique filename
        file_extension = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # Save file
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Validate image format
        if not validate_image_format(file_path):
            os.remove(file_path)
            raise HTTPException(status_code=400, detail="Unsupported image format")
        
        return {
            "success": True,
            "message": "Image uploaded successfully",
            "file_path": file_path,
            "filename": unique_filename
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.post("/process", response_model=TryOnResponse)
async def process_tryon(
    file_path: str = Form(...),
    prompt: str = Form(...),
    region: ClothingRegion = Form(...),
    negative_prompt: Optional[str] = Form("blurry, low quality, distorted, deformed"),
    steps: int = Form(20),
    guidance_scale: float = Form(7.5)
):
    """
    Process virtual try-on request
    """
    try:
        # Validate file exists
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="Image file not found")
        
        # Create request object
        request = TryOnRequest(
            prompt=prompt,
            region=region,
            negative_prompt=negative_prompt,
            steps=steps,
            guidance_scale=guidance_scale
        )
        
        # Process try-on
        result = tryon_service.process_tryon(file_path, request)
        
        if not result.success:
            raise HTTPException(status_code=500, detail=result.message)
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

@router.get("/mask-preview")
async def get_mask_preview(file_path: str, region: ClothingRegion):
    """
    Get a preview of the mask that will be used for the specified region
    """
    try:
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="Image file not found")
        
        mask_path = tryon_service.create_mask_preview(file_path, region.value)
        
        if mask_path and os.path.exists(mask_path):
            return FileResponse(mask_path, media_type="image/png")
        else:
            raise HTTPException(status_code=500, detail="Failed to generate mask preview")
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Mask preview failed: {str(e)}")

@router.get("/model-info")
async def get_model_info():
    """
    Get information about the loaded model
    """
    return tryon_service.get_model_info()

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    model_info = tryon_service.get_model_info()
    return {
        "status": "healthy" if model_info["is_loaded"] else "model_not_loaded",
        "model_info": model_info
    }
