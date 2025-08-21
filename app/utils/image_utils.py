import cv2
import numpy as np
from PIL import Image, ImageFilter
from typing import Tuple, Optional
import os

def resize_image(image: Image.Image, target_size: int = 512) -> Image.Image:
    """
    Resize image while maintaining aspect ratio
    """
    width, height = image.size
    
    # Calculate new dimensions
    if width > height:
        new_width = target_size
        new_height = int(height * target_size / width)
    else:
        new_height = target_size
        new_width = int(width * target_size / height)
    
    # Resize image
    resized = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    # Create new image with target size and paste resized image
    result = Image.new('RGB', (target_size, target_size), (255, 255, 255))
    x_offset = (target_size - new_width) // 2
    y_offset = (target_size - new_height) // 2
    result.paste(resized, (x_offset, y_offset))
    
    return result

def convert_to_rgb(image: Image.Image) -> Image.Image:
    """
    Convert image to RGB format
    """
    if image.mode != 'RGB':
        return image.convert('RGB')
    return image

def save_image(image: Image.Image, path: str) -> bool:
    """
    Save image to specified path
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        image.save(path, format='PNG', quality=95)
        return True
    except Exception as e:
        print(f"Error saving image: {e}")
        return False

def load_image(path: str) -> Optional[Image.Image]:
    """
    Load image from path
    """
    try:
        return Image.open(path)
    except Exception as e:
        print(f"Error loading image: {e}")
        return None

def apply_gaussian_blur(image: Image.Image, radius: float = 2.0) -> Image.Image:
    """
    Apply Gaussian blur to image
    """
    return image.filter(ImageFilter.GaussianBlur(radius=radius))

def create_padding(image: Image.Image, padding: int = 20) -> Image.Image:
    """
    Add padding around the image
    """
    width, height = image.size
    new_size = (width + 2 * padding, height + 2 * padding)
    
    padded_image = Image.new('RGB', new_size, (255, 255, 255))
    padded_image.paste(image, (padding, padding))
    
    return padded_image

def numpy_to_pil(numpy_image: np.ndarray) -> Image.Image:
    """
    Convert numpy array to PIL Image
    """
    if numpy_image.dtype != np.uint8:
        numpy_image = (numpy_image * 255).astype(np.uint8)
    
    if len(numpy_image.shape) == 3:
        return Image.fromarray(numpy_image, 'RGB')
    else:
        return Image.fromarray(numpy_image, 'L')

def pil_to_numpy(pil_image: Image.Image) -> np.ndarray:
    """
    Convert PIL Image to numpy array
    """
    return np.array(pil_image)

def validate_image_format(file_path: str) -> bool:
    """
    Validate if file is a supported image format
    """
    valid_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.bmp'}
    return os.path.splitext(file_path.lower())[1] in valid_extensions
