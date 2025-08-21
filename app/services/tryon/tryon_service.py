import os
import time
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from typing import Optional, Tuple
import numpy as np
import io
import base64

# Try to import AI dependencies with fallback
try:
    import torch
    from diffusers import StableDiffusionInpaintPipeline
    TORCH_AVAILABLE = True
except ImportError as e:
    print(f"Warning: PyTorch/Diffusers not available: {e}")
    TORCH_AVAILABLE = False
    # Create dummy classes for fallback
    class StableDiffusionInpaintPipeline:
        @classmethod
        def from_pretrained(cls, *args, **kwargs):
            return None

from ..utils.image_utils import resize_image, convert_to_rgb, save_image
from ..utils.mask_utils import MaskGenerator
from .tryon_schema import TryOnRequest, TryOnResponse

class VirtualTryOnService:
    """Core service for virtual try-on functionality"""
    
    def __init__(self, model_name: str = "runwayml/stable-diffusion-inpainting"):
        self.model_name = model_name
        self.pipeline = None
        self.mask_generator = MaskGenerator()
        self.device = "cpu"  # Default to CPU
        
        if TORCH_AVAILABLE:
            self.device = "cuda" if torch.cuda.is_available() else "cpu"
            self._initialize_pipeline()
        else:
            print("⚠️  AI models not available. Running in demo mode.")
    
    def _initialize_pipeline(self):
        """Initialize the inpainting pipeline"""
        if not TORCH_AVAILABLE:
            print("⚠️  PyTorch not available. Cannot load AI models.")
            return
            
        try:
            print(f"Loading model {self.model_name} on {self.device}...")
            self.pipeline = StableDiffusionInpaintPipeline.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                safety_checker=None,
                requires_safety_checker=False
            )
            
            if self.device == "cuda":
                self.pipeline = self.pipeline.to("cuda")
                # Enable memory efficient attention if available
                try:
                    self.pipeline.enable_attention_slicing()
                    self.pipeline.enable_xformers_memory_efficient_attention()
                except:
                    pass
            
            print("Model loaded successfully!")
            
        except Exception as e:
            print(f"Error loading model: {e}")
            print("You can still use the application for mask preview and testing.")
            self.pipeline = None
    
    def process_tryon(
        self,
        image_path: str,
        request: TryOnRequest,
        output_dir: str = "static/results"
    ) -> TryOnResponse:
        """
        Process virtual try-on request
        """
        start_time = time.time()
        
        try:
            # Check if we should use demo mode
            if self.pipeline is None or not TORCH_AVAILABLE:
                return self._demo_mode_processing(image_path, request, output_dir, start_time)
            
            # Load and preprocess image
            image = Image.open(image_path)
            image = convert_to_rgb(image)
            image = resize_image(image, target_size=512)
            
            # Generate mask for the specified region
            mask = self.mask_generator.create_region_mask(image, request.region)
            
            # Enhance prompt based on region
            enhanced_prompt = self._enhance_prompt(request.prompt, request.region)
            
            # Perform inpainting
            result_image = self.pipeline(
                prompt=enhanced_prompt,
                image=image,
                mask_image=mask,
                negative_prompt=request.negative_prompt,
                num_inference_steps=request.steps,
                guidance_scale=request.guidance_scale,
                height=512,
                width=512
            ).images[0]
            
            # Save results
            os.makedirs(output_dir, exist_ok=True)
            timestamp = int(time.time())
            
            result_path = os.path.join(output_dir, f"tryon_result_{timestamp}.png")
            mask_path = os.path.join(output_dir, f"mask_{timestamp}.png")
            
            # Save images
            save_image(result_image, result_path)
            save_image(mask, mask_path)
            
            processing_time = time.time() - start_time
            
            return TryOnResponse(
                success=True,
                message="Virtual try-on completed successfully",
                result_image_path=result_path,
                mask_image_path=mask_path,
                processing_time=processing_time
            )
            
        except Exception as e:
            return TryOnResponse(
                success=False,
                message=f"Error during processing: {str(e)}"
            )
    
    def _demo_mode_processing(
        self,
        image_path: str,
        request: TryOnRequest,
        output_dir: str,
        start_time: float
    ) -> TryOnResponse:
        """
        Demo mode processing that creates realistic example outputs
        """
        try:
            # Load and preprocess image
            image = Image.open(image_path)
            image = convert_to_rgb(image)
            image = resize_image(image, target_size=512)
            
            # Generate mask using available utils
            mask = self.mask_generator.create_region_mask(image, request.region)
            
            # Create a demo result image
            result_image = self._create_demo_result(image, mask, request.prompt, request.region)
            
            # Save results
            os.makedirs(output_dir, exist_ok=True)
            timestamp = int(time.time())
            
            result_path = os.path.join(output_dir, f"demo_result_{timestamp}.png")
            mask_path = os.path.join(output_dir, f"mask_{timestamp}.png")
            
            # Save images
            save_image(result_image, result_path)
            save_image(mask, mask_path)
            
            processing_time = time.time() - start_time
            
            return TryOnResponse(
                success=True,
                message="✨ Demo Mode: Simulated virtual try-on completed! (AI models will provide actual results when properly installed)",
                result_image_path=result_path,
                mask_image_path=mask_path,
                processing_time=processing_time
            )
            
        except Exception as e:
            return TryOnResponse(
                success=False,
                message=f"Error in demo mode: {str(e)}"
            )
    
    def _create_demo_result(self, image: Image.Image, mask: Image.Image, prompt: str, region: str) -> Image.Image:
        """
        Create a demo result that shows what the AI would do
        """
        # Create a copy of the original image
        result = image.copy()
        
        # Create an overlay showing the masked region with a semi-transparent color
        overlay = Image.new('RGBA', image.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        
        # Choose color based on prompt and region
        colors = {
            'blue': (70, 130, 180, 120),
            'red': (220, 20, 60, 120),
            'green': (34, 139, 34, 120),
            'black': (25, 25, 25, 120),
            'white': (245, 245, 245, 120),
            'yellow': (255, 215, 0, 120),
            'purple': (138, 43, 226, 120),
            'pink': (255, 192, 203, 120),
            'brown': (139, 69, 19, 120),
            'orange': (255, 165, 0, 120)
        }
        
        # Try to extract color from prompt
        prompt_lower = prompt.lower()
        chosen_color = (100, 100, 100, 120)  # default gray
        for color_name, color_value in colors.items():
            if color_name in prompt_lower:
                chosen_color = color_value
                break
        
        # Apply color overlay to masked areas
        mask_array = np.array(mask)
        for y in range(mask_array.shape[0]):
            for x in range(mask_array.shape[1]):
                if mask_array[y, x] > 128:  # If mask is white (to be inpainted)
                    draw.point((x, y), chosen_color)
        
        # Blend the overlay with the original image
        result = Image.alpha_composite(result.convert('RGBA'), overlay)
        result = result.convert('RGB')
        
        # Add demo text overlay
        try:
            font = ImageFont.truetype("arial.ttf", 24)
        except:
            font = ImageFont.load_default()
        
        draw_final = ImageDraw.Draw(result)
        demo_text = f"🎭 DEMO: {prompt[:30]}..."
        
        # Add text with background
        text_bbox = draw_final.textbbox((0, 0), demo_text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        # Position text at bottom
        text_x = 10
        text_y = result.height - text_height - 10
        
        # Draw background rectangle
        draw_final.rectangle([
            text_x - 5, text_y - 5,
            text_x + text_width + 5, text_y + text_height + 5
        ], fill=(0, 0, 0, 180))
        
        # Draw text
        draw_final.text((text_x, text_y), demo_text, font=font, fill=(255, 255, 255))
        
        return result
    
    def _enhance_prompt(self, prompt: str, region: str) -> str:
        """
        Enhance the prompt based on the clothing region
        """
        base_enhancements = "high quality, detailed, realistic, well-fitted"
        
        if region.lower() == "upper":
            region_specific = "upper body clothing, shirt, top, jacket"
        else:  # lower
            region_specific = "lower body clothing, pants, trousers, skirt"
        
        return f"{prompt}, {region_specific}, {base_enhancements}"
    
    def create_mask_preview(self, image_path: str, region: str) -> Optional[str]:
        """
        Create a preview of the mask that will be used
        """
        try:
            image = Image.open(image_path)
            image = convert_to_rgb(image)
            image = resize_image(image, target_size=512)
            
            mask = self.mask_generator.create_region_mask(image, region)
            
            # Save mask preview
            timestamp = int(time.time())
            mask_preview_path = f"static/previews/mask_preview_{timestamp}.png"
            os.makedirs(os.path.dirname(mask_preview_path), exist_ok=True)
            
            save_image(mask, mask_preview_path)
            return mask_preview_path
            
        except Exception as e:
            print(f"Error creating mask preview: {e}")
            return None
    
    def get_model_info(self) -> dict:
        """
        Get information about the loaded model
        """
        return {
            "model_name": self.model_name,
            "device": self.device,
            "is_loaded": self.pipeline is not None,
            "torch_available": TORCH_AVAILABLE,
            "cuda_available": torch.cuda.is_available() if TORCH_AVAILABLE else False
        }
