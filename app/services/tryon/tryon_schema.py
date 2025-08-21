from pydantic import BaseModel, Field
from typing import Literal, Optional
from enum import Enum

class ClothingRegion(str, Enum):
    UPPER = "upper"
    LOWER = "lower"

class TryOnRequest(BaseModel):
    """Schema for virtual try-on request"""
    prompt: str = Field(..., description="Description of the clothing item to try on")
    region: ClothingRegion = Field(..., description="Clothing region (upper/lower)")
    negative_prompt: Optional[str] = Field(
        default="blurry, low quality, distorted, deformed", 
        description="Negative prompt for better generation"
    )
    steps: int = Field(default=20, ge=10, le=50, description="Number of inference steps")
    guidance_scale: float = Field(default=7.5, ge=1.0, le=20.0, description="Guidance scale")
    
class TryOnResponse(BaseModel):
    """Schema for virtual try-on response"""
    success: bool
    message: str
    result_image_path: Optional[str] = None
    mask_image_path: Optional[str] = None
    processing_time: Optional[float] = None

class ImageUploadResponse(BaseModel):
    """Schema for image upload response"""
    success: bool
    message: str
    image_path: Optional[str] = None
    image_size: Optional[tuple] = None
