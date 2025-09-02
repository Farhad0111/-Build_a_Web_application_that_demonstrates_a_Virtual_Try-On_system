# 🎭 Virtual Try-On Web Application

> **AI-Powered Fashion Revolution** - Transform your wardrobe with cutting-edge artificial intelligence

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive AI-powered virtual clothing try-on web application that demonstrates advanced inpainting technology. Users can upload their images, select clothing regions (upper or lower body), provide text descriptions of desired clothing items, and receive realistic virtual try-on results with both the final image and mask visualization.

---

## 🌟 Core Application Features

### � **Virtual Try-On System Requirements**

The application demonstrates a complete Virtual Try-On system with the following core functionality:

#### 1. **📤 Image Upload**
- Users can upload their personal images through an intuitive interface
- Supports common image formats (JPG, PNG, JPEG)
- Drag-and-drop functionality for enhanced user experience
- Automatic image validation and optimization

#### 2. **🎯 Region Selection**
Users select one of two target regions for clothing replacement:
- **Upper Region**: For shirts, jackets, tops, blazers, sweaters, hoodies
- **Lower Region**: For pants, skirts, shorts, dresses (lower portion)

#### 3. **✍️ Prompt Input**
- Text-based description of desired clothing item
- Intelligent prompt suggestions based on selected region
- **Example Prompts:**
  - *Upper Region*: "A Hawaiian shirt with tropical palm tree patterns"
  - *Lower Region*: "Dark blue skinny jeans with distressed details"

#### 4. **🎨 Virtual Try-On Processing**
- Advanced AI inpainting technology using Stable Diffusion
- Intelligent mask generation for selected clothing regions
- Real-time processing with progress feedback
- Automatic fitting and style adaptation

#### 5. **📊 Dual Result Display**
The application provides comprehensive result visualization:
- **Final Try-On Image**: The complete result showing the new clothing item seamlessly integrated
- **Mask Image**: Visual representation of the detected and processed region for transparency

### 💻 **Dual Interface Architecture**
- **🎯 Streamlit App**: Interactive, user-friendly interface with real-time feedback
- **⚡ FastAPI Backend**: RESTful API with HTML/CSS/JS frontend for integration
- **📱 Responsive Design**: Optimized for desktop and mobile devices

### � **Application Workflow**

```mermaid
graph TD
    A[👤 User Uploads Image] --> B[🎯 Select Region]
    B --> C[Upper Region<br/>Shirts, Jackets, Tops]
    B --> D[Lower Region<br/>Pants, Skirts, Shorts]
    C --> E[✍️ Enter Clothing Description]
    D --> E
    E --> F[🎨 AI Processing & Inpainting]
    F --> G[📊 Display Results]
    G --> H[🖼️ Final Try-On Image]
    G --> I[🎭 Mask Visualization]
```

### �🔧 **Enhanced User Experience**
- **Drag & Drop Interface** with intuitive file handling
- **Real-time Mask Preview** to visualize detection areas
- **Example Prompts** and guided workflows
- **Advanced Parameters** for fine-tuning results
- **Multiple App Versions** for different use cases

---

## 🏗️ Project Architecture

```
VirtualTryOnApp/
├── 📁 app/                          # FastAPI Backend Application
│   ├── 📁 services/
│   │   └── 📁 tryon/
│   │       ├── 🐍 tryon_service.py      # Core AI virtual try-on logic
│   │       ├── 🐍 tryon_route.py        # FastAPI API routes & endpoints
│   │       └── 🐍 tryon_schema.py       # Pydantic data models
│   └── 📁 utils/
│       ├── 🐍 mask_utils.py             # Advanced mask generation utilities
│       └── 🐍 image_utils.py            # Image processing & optimization
├── 📁 frontend/
│   └── 📄 index.html                    # Modern HTML frontend for FastAPI
├── 📁 static/                           # Static Assets & User Data
│   ├── 📁 css/
│   │   └── 🎨 style.css                 # Custom styles & animations
│   ├── 📁 js/
│   │   └── ⚡ app.js                     # Frontend JavaScript logic
│   ├── 📁 uploads/                      # User uploaded images
│   ├── 📁 results/                      # Generated try-on results
│   └── 📁 previews/                     # Mask preview images
├── 🐍 main.py                           # FastAPI application entry point
├── 🐍 streamlit_app_enhanced.py         # Enhanced Streamlit app (Premium Features)
├── 🐍 install.py                        # Automated dependency installer
├── 📦 requirements.txt                  # Python dependencies
├── 🔧 .env                              # Environment variables
├── 🚫 .gitignore                        # Git ignore rules
└── 📖 README.md                         # This documentation
```

---

## 🚀 Quick Start Guide

### 📋 Prerequisites

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| **Python** | 3.8+ | 3.9+ |
| **RAM** | 8GB | 16GB+ |
| **Storage** | 5GB free | 10GB+ |
| **Internet** | Required for model downloads | Stable connection |
| **GPU** | Optional (CPU supported) | NVIDIA GPU with 4GB+ VRAM |

### ⚡ Installation Options

#### 🎯 **Option 1: Automatic Installation** (Recommended)

```bash
# Clone/Download the project and navigate to directory
cd VirtualTryOnApp

# Run the automated installer
python install.py
```

*The installer automatically handles PyTorch compatibility issues and installs all dependencies.*

#### 🔧 **Option 2: Manual Installation**

```bash
# 1. Navigate to project directory
cd VirtualTryOnApp

# 2. Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
# Edit .env file with your Hugging Face token
echo "HF_TOKEN=your_hugging_face_token_here" >> .env
```

---

## 🎮 Running the Applications

### 🎨 **Enhanced Streamlit App** (Premium Features)

```bash
streamlit run streamlit_app_enhanced.py
```

**✨ Features:**
- **Multi-tab Interface** with organized sections
- **Advanced Analytics Dashboard** for style insights
- **Premium UI** with animations and modern design
- **Enhanced Demo Mode** with realistic simulations
- **Style Suggestions** and intelligent recommendations

### ⚡ **FastAPI + Web Frontend**

```bash
python main.py
```

**🌐 Access Points:**
- **API Documentation**: http://localhost:8000/docs
- **Web Interface**: http://localhost:8000
- **Health Check**: http://localhost:8000/api/tryon/health

---

## � Detailed Usage Guide

### 🎯 **Streamlit Interface Workflow**

1. **📤 Upload Your Image**
   - Click the upload area or drag & drop your photo
   - Supports JPG, PNG, JPEG formats (max 10MB)
   - Automatic image validation and resizing to optimal dimensions

2. **🎯 Select Target Region**
   Choose one of the two available options:
   - **Upper Region**: For replacing shirts, jackets, tops, blazers, sweaters
   - **Lower Region**: For replacing pants, skirts, shorts, lower dress portions

3. **✍️ Describe Your Desired Clothing**
   - Enter a detailed text description of the clothing item you want to try on
   - Use specific details about color, material, style, and patterns
   - Reference the provided example prompts for guidance

4. **⚙️ Adjust Advanced Settings** (Optional)
   - **Inference Steps** (10-50): Controls quality vs processing speed
   - **Guidance Scale** (1.0-20.0): How closely the AI follows your prompt
   - **Negative Prompt**: Specify elements to avoid in the generation

5. **🎨 Generate Virtual Try-On**
   - Click "Generate Virtual Try-On" to start processing
   - View real-time generation progress with status updates
   - AI automatically creates mask for selected region

6. **� View Dual Results**
   - **Final Try-On Image**: See yourself wearing the new clothing item
   - **Mask Image**: Visualize the exact region that was processed
   - Compare side-by-side with your original photo

7. **💾 Download & Share**
   - Save both result images to your device
   - Share with friends or use for fashion planning
   - Archive for future reference

### 🌐 **FastAPI Web Interface Workflow**

1. **📤 Upload**: Use the modern drag-and-drop upload zone to select your image
2. **🎯 Configure**: Choose between Upper Region or Lower Region for clothing replacement
3. **✍️ Describe**: Enter detailed clothing descriptions with specific style requirements
4. **👁️ Preview**: Click "Preview Mask" to validate the AI's region detection accuracy
5. **⚙️ Advanced**: Fine-tune generation parameters for optimal results (optional)
6. **🎨 Generate**: Process your virtual try-on request with real-time status updates
7. **📊 Dual Results**: View both the final try-on image and mask visualization side-by-side
8. **💾 Download**: Save both images for comparison and sharing

---

## 🎨 Prompt Engineering Guide & Examples

### 👔 **Upper Region Clothing Examples**

Perfect for replacing shirts, jackets, tops, blazers, and sweaters:

```
✨ Professional Examples:
"A tailored navy blazer with silver buttons and peaked lapels"
"A crisp white dress shirt with French cuffs and subtle texture"
"A charcoal gray business suit jacket with notched lapels"

🌺 Casual Examples:
"A comfortable oversized hoodie in sage green with kangaroo pocket"
"A vintage band t-shirt with distressed edges and faded graphics"
"A Hawaiian shirt with tropical palm tree patterns and bright colors"

🧥 Outerwear Examples:
"A classic leather jacket in black with asymmetrical zipper"
"A cozy knit sweater in burgundy with cable-knit patterns"
"A denim jacket with patches and vintage wash"
```

### 👖 **Lower Region Clothing Examples**

Perfect for replacing pants, skirts, shorts, and lower dress portions:

```
💼 Professional Examples:
"High-waisted charcoal trousers with creased front and tapered fit"
"A classic pencil skirt in navy blue with knee-length hem"
"Formal black dress pants with straight leg and pressed seams"

👗 Casual & Elegant Examples:
"A flowing midi skirt in floral print with pleated details"
"Distressed blue jeans with rolled cuffs and vintage wash"
"A bohemian maxi skirt with paisley patterns in earth tones"

🏃 Active & Summer Examples:
"High-performance leggings in deep purple with mesh panels"
"Linen shorts in cream color with drawstring waist"
"Denim shorts with frayed hem and relaxed fit"
```

### ✍️ **Prompt Writing Best Practices**

| ✅ **Effective Prompts** | ❌ **Avoid These** |
|-------------------------|-------------------|
| "A fitted red blazer with gold buttons" | "A nice red jacket" |
| "High-waisted black skinny jeans" | "Some black pants" |
| "A floral sundress with spaghetti straps" | "A pretty dress" |
| "A cable-knit wool sweater in cream" | "A warm sweater" |

### 🎯 **Region-Specific Guidelines**

#### **Upper Region Focus:**
- Specify garment type: blazer, shirt, hoodie, jacket
- Include fit details: fitted, loose, oversized, cropped
- Mention neckline: crew neck, V-neck, button-up, hoodie
- Add closure details: buttons, zipper, pullover

#### **Lower Region Focus:**
- Specify garment type: jeans, skirt, shorts, trousers
- Include length: mini, midi, maxi, knee-length, ankle-length
- Mention fit: skinny, straight, wide-leg, high-waisted
- Add style details: pleated, A-line, pencil, bootcut

---

## ⚙️ Advanced Configuration

### 🔧 **Environment Variables** (.env)

```bash
# === REQUIRED CONFIGURATION ===
HF_TOKEN=your_hugging_face_token_here
REMBG_MODEL=KenjieDec/RemBG

# === AI MODEL SETTINGS ===
INPAINT_MODEL=runwayml/stable-diffusion-inpainting
DEVICE=cuda                    # Options: cuda, cpu, mps
TORCH_DTYPE=float16           # Options: float16, float32

# === API CONFIGURATION ===
API_HOST=0.0.0.0
API_PORT=8000
DEBUG_MODE=false

# === IMAGE PROCESSING ===
IMAGE_SIZE=512                # Default resolution
MASK_BLUR=5                   # Mask edge smoothing
MAX_FILE_SIZE=10485760        # 10MB file size limit

# === GENERATION DEFAULTS ===
DEFAULT_STEPS=20              # Inference steps
DEFAULT_GUIDANCE=7.5          # Guidance scale
DEFAULT_STRENGTH=0.8          # Denoising strength
```

### 🎯 **Performance Optimization**

| Setting | CPU Mode | GPU Mode | Description |
|---------|----------|----------|-------------|
| **Image Size** | 512x512 | 768x768 | Higher = better quality, slower |
| **Inference Steps** | 15-20 | 20-30 | More steps = higher quality |
| **Batch Size** | 1 | 2-4 | GPU can handle multiple images |
| **Precision** | float32 | float16 | GPU supports half precision |

---

## 🔌 API Reference

### 📤 **Upload Endpoint**
```http
POST /api/tryon/upload
Content-Type: multipart/form-data

Body: {
  "file": <image_file>
}

Response: {
  "filename": "uploaded_image.jpg",
  "size": 1234567,
  "status": "success"
}
```

### 🎨 **Virtual Try-On Processing**
```http
POST /api/tryon/process
Content-Type: application/json

Body: {
  "image_path": "uploads/user_photo.jpg",
  "region": "upper_region",  // Options: "upper_region", "lower_region"
  "prompt": "A Hawaiian shirt with tropical palm patterns",
  "negative_prompt": "blurry, low quality, distorted",
  "steps": 20,
  "guidance_scale": 7.5
}

Response: {
  "result_path": "results/final_tryon_image.jpg",
  "mask_path": "results/mask_visualization.jpg",
  "processing_time": 45.2,
  "region_processed": "upper_region",
  "status": "success"
}
```

### 👁️ **Mask Preview for Region**
```http
GET /api/tryon/mask-preview?image_path=<path>&region=<upper_region|lower_region>

Response: {
  "mask_preview_path": "previews/mask_preview.jpg",
  "region_detected": true,
  "region_type": "upper_region",
  "confidence": 0.95,
  "mask_area_percentage": 23.5
}
```

### 📊 **Result Information**
```http
GET /api/tryon/result-info?result_id=<result_id>

Response: {
  "original_image": "uploads/original.jpg",
  "final_result": "results/final_tryon.jpg",
  "mask_visualization": "results/mask_used.jpg",
  "prompt_used": "A Hawaiian shirt with tropical patterns",
  "region_processed": "upper_region",
  "processing_metadata": {
    "inference_steps": 20,
    "guidance_scale": 7.5,
    "processing_time": 45.2
  }
}
```

---

## 💡 Tips for Optimal Virtual Try-On Results

### 📸 **Image Upload Guidelines**

| ✅ **Best Practices for Photos** | ❌ **Avoid These Issues** |
|----------------------------------|---------------------------|
| Clear, well-lit photos with natural lighting | Dark, shadowy, or poorly lit images |
| Face camera directly (front-facing pose) | Profile views or angled shots |
| Wear fitted clothing for accurate detection | Oversized, baggy, or loose clothing |
| Simple, uncluttered backgrounds | Busy patterns or complex backgrounds |
| High resolution images (512px minimum) | Very small or low-quality images |
| Good contrast between clothing and skin | Similar colors that blend together |
| Full body or upper/lower body visible | Cropped images missing key regions |

### 🎯 **Region Selection Strategy**

#### **Upper Region Works Best For:**
- Shirts, blouses, t-shirts
- Jackets, blazers, coats
- Sweaters, hoodies, cardigans
- Tank tops, camisoles
- Vests and waistcoats

#### **Lower Region Works Best For:**
- Jeans, trousers, pants
- Skirts (mini, midi, maxi)
- Shorts and bermudas
- Leggings and tights
- Lower portion of dresses

### ✍️ **Prompt Engineering Mastery**

```bash
# 🎯 Optimal Structure: [Garment Type] + [Color] + [Material] + [Style] + [Details]
Perfect Example: "A fitted black blazer in wool with silver buttons and peak lapels"

# 🎨 Use Specific Fashion Terminology
✅ Effective: "tailored", "oversized", "cropped", "high-waisted", "slim-fit"
❌ Avoid: "big", "small", "nice", "pretty", "good"

# 🧵 Specify Materials and Textures
✅ Effective: "cotton", "denim", "silk", "leather", "wool", "linen", "knit"
❌ Avoid: "fabric", "material", "cloth", "stuff"

# 🎭 Add Style and Context
✅ Effective: "business casual", "vintage inspired", "streetwear style", "bohemian"
❌ Avoid: "fashionable", "trendy", "stylish", "cool"

# 🌈 Color and Pattern Specifications
✅ Effective: "navy blue", "forest green", "floral print", "striped pattern"
❌ Avoid: "dark", "light", "colorful", "patterned"
```

### 🔧 **Technical Parameter Optimization**

| Setting | Recommended Range | Effect on Results |
|---------|------------------|-------------------|
| **Inference Steps** | 20-30 (optimal: 25) | Higher = better quality, slower processing |
| **Guidance Scale** | 7.0-12.0 (optimal: 7.5) | Higher = closer to prompt, may reduce realism |
| **Image Resolution** | 512x512 to 768x768 | Higher = more detail, requires more processing power |
| **Mask Blur** | 3-7 pixels (optimal: 5) | Higher = smoother edges, more natural blending |

---

## 🛠️ Troubleshooting Guide

### ⚠️ **Common Issues & Solutions**

#### **🔴 Model Loading Failed**
```bash
Issue: "Failed to load Stable Diffusion model"
Solutions:
1. Check internet connection
2. Verify HF_TOKEN in .env file
3. Ensure 5GB+ free disk space
4. Try: pip install --upgrade diffusers transformers
```

#### **💾 Out of Memory Error**
```bash
Issue: "CUDA out of memory" or "RuntimeError"
Solutions:
1. Reduce image size to 512x512
2. Set DEVICE=cpu in .env
3. Lower inference steps to 15
4. Close other GPU applications
```

#### **🎭 Poor Generation Quality**
```bash
Issue: Unrealistic or poor-quality results
Solutions:
1. Improve prompt specificity
2. Increase inference steps (25-30)
3. Adjust guidance scale (8.0-12.0)
4. Use better source images
5. Check mask preview accuracy
```

#### **🐍 Import Errors**
```bash
Issue: "ModuleNotFoundError" or "ImportError"
Solutions:
1. Run: python install.py
2. Activate virtual environment
3. Manual install: pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

### 🚀 **Performance Optimization**

| Component | Optimization Strategy |
|-----------|---------------------|
| **CPU** | Use lightweight models, reduce batch size |
| **GPU** | Enable mixed precision, optimize CUDA |
| **RAM** | Clear cache regularly, use image streaming |
| **Storage** | Use SSD, enable model caching |

## 🎯 Application Demonstration Examples

### 📱 **Example Workflow: Upper Region Try-On**

```
1. Upload: User uploads a clear photo facing the camera
2. Select: Choose "Upper Region" for shirt/jacket replacement
3. Prompt: "A Hawaiian shirt with tropical palm tree patterns and bright colors"
4. Process: AI generates mask for upper body area
5. Result: 
   - Final Image: User wearing the Hawaiian shirt
   - Mask Image: Shows exactly which area was processed
```

### � **Example Workflow: Lower Region Try-On**

```
1. Upload: User uploads a full-body or lower-body photo
2. Select: Choose "Lower Region" for pants/skirt replacement
3. Prompt: "Dark blue skinny jeans with distressed details"
4. Process: AI generates mask for lower body area
5. Result:
   - Final Image: User wearing the new jeans
   - Mask Image: Shows the processed lower region
```

### 🎨 **Sample Results Display**

The application provides dual visualization:

```
[Original Photo] → [AI Processing] → [Final Result + Mask]
                                      ├─ Try-On Image
                                      └─ Mask Visualization
```

This transparency allows users to understand exactly:
- Which region was processed
- How accurately the AI detected the target area
- The quality and precision of the inpainting process

---

## 🔮 Roadmap & Future Enhancements

### 🎯 **Version 2.0 Goals**

- [ ] **👥 Multi-Person Support**: Try-on for multiple people in one image
- [ ] **🎨 Custom Mask Drawing**: Manual region selection interface for precise control
- [ ] **📦 Batch Processing**: Multiple images and prompts processed simultaneously
- [ ] **🎭 Style Transfer**: Apply existing clothing styles to new items
- [ ] **🤖 3D Pose Integration**: Enhanced body understanding and realistic fitting
- [ ] **📱 Mobile App**: Native iOS and Android applications
- [ ] **🔄 Real-time Processing**: Webcam-based live try-on experience
- [ ] **🎯 Fine-tuned Regions**: Accessories, shoes, and jewelry support

### 🛠️ **Technical Improvements**

- [ ] **⚡ Model Optimization**: Faster inference with quantization and optimization
- [ ] **🎯 Enhanced Segmentation**: More accurate body part detection algorithms
- [ ] **🎨 Higher Quality Output**: Support for 1024x1024 and higher resolutions
- [ ] **💾 Database Integration**: User profiles, history tracking, and preferences
- [ ] **🔐 User Authentication**: Secure accounts and personalized experiences
- [ ] **☁️ Cloud Deployment**: Scalable cloud infrastructure for better performance
- [ ] **📊 Analytics Dashboard**: Usage statistics and user behavior insights

---

## 📄 License & Legal

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

### 🤖 **AI Model Licenses**
- **Stable Diffusion**: CreativeML Open RAIL-M License
- **RemBG**: Apache License 2.0
- **Hugging Face Transformers**: Apache License 2.0

---

## 🤝 Contributing

We welcome contributions from the community! Here's how to get started:

### 🔧 **Development Setup**

```bash
# 1. Fork and clone the repository
git clone https://github.com/yourusername/VirtualTryOnApp.git
cd VirtualTryOnApp

# 2. Create a feature branch
git checkout -b feature/amazing-new-feature

# 3. Set up development environment
python -m venv dev-env
source dev-env/bin/activate  # or dev-env\Scripts\activate on Windows
pip install -r requirements.txt

# 4. Make your changes and test
python -m pytest tests/  # if tests exist
streamlit run streamlit_app_enhanced.py  # test the app

# 5. Submit a pull request
git push origin feature/amazing-new-feature
```

### 📝 **Contribution Guidelines**

- **🐛 Bug Reports**: Use GitHub issues with detailed reproduction steps
- **✨ Feature Requests**: Open an issue with use case and benefits
- **📖 Documentation**: Improve README, add code comments
- **🧪 Testing**: Add unit tests for new functionality
- **🎨 Code Style**: Follow PEP 8 conventions

---

## 🆘 Support & Community

### 💬 **Get Help**

- **📚 Documentation**: Check this README and inline code comments
- **🐛 Issues**: Search existing GitHub issues or create new ones
- **💡 Discussions**: Use GitHub Discussions for questions and ideas
- **📧 Contact**: Reach out to the development team

### 🌟 **Show Your Support**

If this project helps you, please consider:
- ⭐ **Star the repository** on GitHub
- 🐛 **Report bugs** and suggest improvements
- 📖 **Improve documentation** and examples
- 🔄 **Share with others** who might find it useful

---

## 🙏 Acknowledgments

Special thanks to the amazing open-source community:

- **🎨 [Stability AI](https://stability.ai/)** - Stable Diffusion models
- **🤗 [Hugging Face](https://huggingface.co/)** - Model hosting and transformers
- **🎭 [RemBG Team](https://github.com/danielgatis/rembg)** - Background removal
- **⚡ [Streamlit](https://streamlit.io/)** - Amazing app framework
- **🚀 [FastAPI](https://fastapi.tiangolo.com/)** - Modern web framework
- **🐍 [Python Community](https://www.python.org/)** - The foundation of it all

---

<div align="center">

### ⚡ **Ready to Transform Your Wardrobe with AI?**

**[🚀 Get Started Now](#-quick-start-guide)** | **[📖 Read the Docs](#-detailed-usage-guide)** | **[🤝 Contribute](#-contributing)**

---

*Made with ❤️ by AI enthusiasts for the fashion-forward community*

**⭐ Star this repo if it helped you!**

</div>

### Installation

#### Option 1: Automatic Installation (Recommended)

```bash
python install.py
```

This script will automatically handle PyTorch compatibility issues and install all dependencies.

#### Option 2: Manual Installation

1. **Clone or download the project**
   ```bash
   cd VirtualTryOnApp
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Update `.env` file with your Hugging Face token:
   ```
   HF_TOKEN=your_hugging_face_token_here
   ```

### Running the Applications

#### Option 1: Safe Streamlit App (Recommended for first-time users)

```bash
streamlit run streamlit_app_safe.py
```

- Handles import errors gracefully
- Works even with partial installations
- Shows clear error messages and installation guides

#### Option 2: Full Streamlit App

```bash
streamlit run streamlit_app.py
```

- Full functionality when all dependencies are installed
- Interactive interface with real-time feedback
- Perfect for testing and experimentation

#### Option 3: FastAPI + HTML Frontend

```bash
python main.py
```

- API: http://localhost:8000
- Web Interface: http://localhost:8000
- RESTful API endpoints for integration

### Troubleshooting Installation

If you encounter PyTorch import errors:

1. **Try the safe version first:**
   ```bash
   streamlit run streamlit_app_safe.py
   ```

2. **Run the installation script:**
   ```bash
   python install.py
   ```

3. **Manual PyTorch installation:**
   ```bash
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
   ```

## 📖 How to Use

### Streamlit Interface

1. **Upload Image**: Click or drag-and-drop your photo
2. **Select Region**: Choose upper body (shirts, jackets) or lower body (pants, skirts)
3. **Describe Clothing**: Enter a detailed description or use example prompts
4. **Adjust Settings**: Modify inference steps and guidance scale if needed
5. **Generate**: Click "Generate Virtual Try-On"
6. **Download**: Save your result image

### FastAPI Interface

1. **Upload**: Use the upload zone to select your image
2. **Configure**: Choose region and enter clothing description
3. **Preview**: Click "Preview Mask" to see the detection area
4. **Advanced**: Adjust generation parameters if needed
5. **Generate**: Click "Generate Virtual Try-On"
6. **View Results**: See both the result and mask used

## 🎯 Usage Examples

### Upper Body Examples
- "A elegant black blazer with silver buttons"
- "A casual denim jacket with patches"
- "A colorful Hawaiian shirt with tropical patterns"
- "A formal white dress shirt"
- "A cozy knit sweater in burgundy"

### Lower Body Examples
- "Dark blue skinny jeans"
- "A flowing maxi skirt in floral print"
- "Formal black trousers"
- "Casual khaki cargo shorts"
- "A pleated midi skirt in navy blue"

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# Required
HF_TOKEN=your_hugging_face_token
REMBG_MODEL=KenjieDec/RemBG

# Model settings
INPAINT_MODEL=runwayml/stable-diffusion-inpainting
DEVICE=cuda  # or cpu

# API settings
API_HOST=0.0.0.0
API_PORT=8000

# Processing settings
IMAGE_SIZE=512
MASK_BLUR=5
INPAINT_STEPS=20
GUIDANCE_SCALE=7.5
```

### Advanced Parameters

- **Inference Steps** (10-50): More steps = higher quality but slower
- **Guidance Scale** (1.0-20.0): Higher values follow prompt more closely
- **Negative Prompt**: Specify what to avoid in generation

## 🔧 API Endpoints

### POST `/api/tryon/upload`
Upload an image for processing

### POST `/api/tryon/process`
Process virtual try-on request

### GET `/api/tryon/mask-preview`
Get mask preview for selected region

### GET `/api/tryon/model-info`
Get information about loaded model

### GET `/api/tryon/health`
Health check endpoint

## 💡 Tips for Best Results

### Image Quality
- Use clear, well-lit photos
- Face the camera directly
- Wear fitting clothes for better detection
- Avoid busy backgrounds
- Ensure good contrast between clothing and background

### Prompt Writing
- Be specific about colors, materials, and style
- Include details like "fitted", "loose", "patterned"
- Mention specific garment types (blazer vs jacket)
- Use fashion terminology when appropriate

### Technical Settings
- Start with default settings (20 steps, 7.5 guidance)
- Increase steps for higher quality
- Adjust guidance scale based on prompt complexity
- Use negative prompts to avoid unwanted elements

## 🛠️ Troubleshooting

### Common Issues

1. **Model Loading Failed**
   - Check internet connection
   - Verify Hugging Face token
   - Ensure sufficient disk space (5GB+)

2. **Out of Memory Error**
   - Reduce image size in settings
   - Use CPU instead of GPU
   - Close other applications

3. **Poor Results**
   - Try different prompts
   - Adjust guidance scale
   - Use better source images
   - Check mask preview

### Performance Optimization

- **GPU**: Significantly faster processing
- **RAM**: 8GB+ recommended for smooth operation
- **Storage**: SSD recommended for faster model loading

## 🔮 Future Enhancements

- [ ] Multiple clothing items support
- [ ] Custom mask drawing interface
- [ ] Batch processing
- [ ] Style transfer options
- [ ] 3D pose estimation integration
- [ ] Real-time webcam try-on
- [ ] Mobile app version

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 🆘 Support

For issues and questions:
- Check the troubleshooting section
- Review the GitHub issues
- Contact the development team

## 🙏 Acknowledgments

- Stability AI for Stable Diffusion
- Hugging Face for model hosting
- RemBG for background removal
- Streamlit and FastAPI communities

---

**⚡ Ready to transform your wardrobe with AI? Get started now!**
