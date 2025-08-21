import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from typing import Tuple, Optional, List

# Try to import rembg with fallback
try:
    import rembg
    from rembg import bg
    REMBG_AVAILABLE = True
except ImportError:
    print("Warning: RemBG not available. Using basic mask generation.")
    REMBG_AVAILABLE = False

try:
    import torch
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False

class MaskGenerator:
    """Generate masks for different clothing regions"""
    
    def __init__(self):
        self.rembg_session = None
        self._init_rembg()
    
    def _init_rembg(self):
        """Initialize RemBG for background removal"""
        if not REMBG_AVAILABLE:
            print("Warning: RemBG not available. Using basic mask generation.")
            self.rembg_session = None
            return
            
        try:
            # Use a more suitable model for human segmentation
            self.rembg_session = rembg.new_session('u2net_human_seg')
        except Exception as e:
            print(f"Warning: Could not initialize RemBG: {e}")
            self.rembg_session = None
    
    def create_region_mask(self, image: Image.Image, region: str) -> Image.Image:
        """
        Create a mask for the specified clothing region
        """
        if region.lower() == "upper":
            return self._create_upper_body_mask(image)
        elif region.lower() == "lower":
            return self._create_lower_body_mask(image)
        else:
            raise ValueError(f"Unsupported region: {region}")
    
    def _create_upper_body_mask(self, image: Image.Image) -> Image.Image:
        """
        Create mask for upper body region (shirts, jackets, tops)
        """
        width, height = image.size
        
        # Create a basic upper body mask shape
        mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(mask)
        
        # Define upper body region (approximate)
        # This is a simplified approach - in production, you'd use pose detection
        center_x = width // 2
        
        # Upper body region coordinates
        top_y = int(height * 0.15)  # Start from neck area
        bottom_y = int(height * 0.65)  # End around waist
        
        # Create an elliptical region for upper body
        left_x = int(width * 0.25)
        right_x = int(width * 0.75)
        
        # Draw the main body area
        draw.ellipse([left_x, top_y, right_x, bottom_y], fill=255)
        
        # Add sleeve areas
        sleeve_width = int(width * 0.15)
        sleeve_top = int(height * 0.25)
        sleeve_bottom = int(height * 0.55)
        
        # Left sleeve
        draw.ellipse([left_x - sleeve_width, sleeve_top, left_x + 20, sleeve_bottom], fill=255)
        # Right sleeve
        draw.ellipse([right_x - 20, sleeve_top, right_x + sleeve_width, sleeve_bottom], fill=255)
        
        # Apply some blur to soften edges
        mask = mask.filter(ImageFilter.GaussianBlur(radius=5))
        
        # Try to refine with human segmentation if available
        if self.rembg_session:
            try:
                refined_mask = self._refine_with_human_seg(image, mask, "upper")
                return refined_mask
            except Exception as e:
                print(f"Warning: Could not refine mask with human segmentation: {e}")
        
        return mask
    
    def _create_lower_body_mask(self, image: Image.Image) -> Image.Image:
        """
        Create mask for lower body region (pants, skirts)
        """
        width, height = image.size
        
        # Create a basic lower body mask shape
        mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(mask)
        
        # Define lower body region coordinates
        center_x = width // 2
        top_y = int(height * 0.55)  # Start from waist area
        bottom_y = int(height * 0.95)  # End near bottom
        
        # Create main lower body area
        left_x = int(width * 0.35)
        right_x = int(width * 0.65)
        
        # Draw the main lower body area (pants/skirt area)
        draw.rectangle([left_x, top_y, right_x, bottom_y], fill=255)
        
        # Add leg areas for pants
        leg_width = int(width * 0.12)
        leg_top = int(height * 0.65)
        
        # Left leg
        left_leg_center = int(width * 0.4)
        draw.ellipse([left_leg_center - leg_width, leg_top, 
                     left_leg_center + leg_width, bottom_y], fill=255)
        
        # Right leg
        right_leg_center = int(width * 0.6)
        draw.ellipse([right_leg_center - leg_width, leg_top, 
                     right_leg_center + leg_width, bottom_y], fill=255)
        
        # Apply some blur to soften edges
        mask = mask.filter(ImageFilter.GaussianBlur(radius=5))
        
        # Try to refine with human segmentation if available
        if self.rembg_session:
            try:
                refined_mask = self._refine_with_human_seg(image, mask, "lower")
                return refined_mask
            except Exception as e:
                print(f"Warning: Could not refine mask with human segmentation: {e}")
        
        return mask
    
    def _refine_with_human_seg(self, image: Image.Image, base_mask: Image.Image, region: str) -> Image.Image:
        """
        Refine the base mask using human segmentation
        """
        if not REMBG_AVAILABLE or self.rembg_session is None:
            print("Warning: RemBG not available. Using basic mask.")
            return base_mask
            
        # Get human silhouette
        image_np = np.array(image)
        human_mask = rembg.remove(image_np, session=self.rembg_session, only_mask=True)
        human_mask_pil = Image.fromarray(human_mask).convert('L')
        
        # Combine base mask with human segmentation
        base_mask_np = np.array(base_mask)
        human_mask_np = np.array(human_mask_pil)
        
        # Create intersection - only keep mask where human is detected
        refined_mask_np = np.minimum(base_mask_np, human_mask_np)
        
        return Image.fromarray(refined_mask_np, mode='L')
    
    def create_manual_mask(self, image: Image.Image, coordinates: List[Tuple[int, int]]) -> Image.Image:
        """
        Create a mask from manually selected coordinates (for future enhancement)
        """
        width, height = image.size
        mask = Image.new('L', (width, height), 0)
        draw = ImageDraw.Draw(mask)
        
        if len(coordinates) > 2:
            draw.polygon(coordinates, fill=255)
        
        # Apply blur to soften edges
        mask = mask.filter(ImageFilter.GaussianBlur(radius=3))
        
        return mask
    
    def dilate_mask(self, mask: Image.Image, iterations: int = 2) -> Image.Image:
        """
        Dilate mask to expand the area slightly
        """
        mask_np = np.array(mask)
        kernel = np.ones((5, 5), np.uint8)
        dilated = cv2.dilate(mask_np, kernel, iterations=iterations)
        return Image.fromarray(dilated, mode='L')
    
    def erode_mask(self, mask: Image.Image, iterations: int = 1) -> Image.Image:
        """
        Erode mask to shrink the area slightly
        """
        mask_np = np.array(mask)
        kernel = np.ones((3, 3), np.uint8)
        eroded = cv2.erode(mask_np, kernel, iterations=iterations)
        return Image.fromarray(eroded, mode='L')

def create_simple_clothing_mask(image: Image.Image, region: str) -> Image.Image:
    """
    Simple function to create clothing masks without class instantiation
    """
    mask_gen = MaskGenerator()
    return mask_gen.create_region_mask(image, region)
