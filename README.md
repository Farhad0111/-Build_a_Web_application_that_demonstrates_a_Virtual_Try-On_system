# 🎭 Virtual Try-On Application

> **AI-Powered Fashion Revolution** - Transform your wardrobe with cutting-edge artificial intelligence

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive AI-powered virtual clothing try-on application that uses **Stable Diffusion Inpainting** to generate realistic clothing visualizations. Features both an interactive **Streamlit** interface and a robust **FastAPI** backend with modern web frontend.

---

## 🌟 Key Features

### 🎨 **AI-Powered Virtual Try-On**
- **Stable Diffusion Inpainting** for photorealistic clothing generation
- **Smart Region Detection** with automatic mask generation
- **Advanced Demo Mode** with realistic simulations when AI unavailable

### 💻 **Dual Interface Architecture**
- **🎯 Streamlit App**: Interactive, user-friendly interface with real-time feedback
- **⚡ FastAPI Backend**: RESTful API with HTML/CSS/JS frontend for integration
- **📱 Responsive Design**: Optimized for desktop and mobile devices

### 🔧 **Enhanced User Experience**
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

1. **📤 Upload Image**
   - Click the upload area or drag & drop your photo
   - Supports JPG, PNG, JPEG formats
   - Automatic image validation and resizing

2. **🎯 Select Target Region**
   - **Upper Body**: Shirts, jackets, blazers, sweaters
   - **Lower Body**: Pants, skirts, shorts, dresses

3. **✍️ Describe Clothing**
   - Use the text input to describe desired clothing
   - Reference the provided example prompts
   - Be specific about colors, materials, and styles

4. **⚙️ Adjust Advanced Settings**
   - **Inference Steps** (10-50): Quality vs speed trade-off
   - **Guidance Scale** (1.0-20.0): How closely to follow the prompt
   - **Negative Prompt**: Specify what to avoid

5. **🎨 Generate & Preview**
   - Click "Generate Virtual Try-On"
   - View real-time generation progress
   - Preview mask detection area

6. **💾 Download Results**
   - Save your generated images
   - Compare with original photo
   - Share or use for fashion planning

### 🌐 **FastAPI Interface Workflow**

1. **📤 Upload**: Use the modern upload zone to select images
2. **🔧 Configure**: Choose region and enter detailed clothing descriptions
3. **👁️ Preview**: Click "Preview Mask" to validate detection areas
4. **⚙️ Advanced**: Fine-tune generation parameters for optimal results
5. **🎨 Generate**: Process your virtual try-on request
6. **📊 Results**: View generated images alongside mask visualizations

---

## 🎨 Prompt Engineering Examples

### 👔 **Upper Body Inspirations**
```
✨ Professional: "A tailored navy blazer with silver buttons and peaked lapels"
🌺 Casual: "A comfortable oversized hoodie in sage green with kangaroo pocket"
🎨 Creative: "A vintage band t-shirt with distressed edges and faded graphics"
💼 Formal: "A crisp white dress shirt with French cuffs and subtle texture"
🧥 Outerwear: "A classic leather jacket in black with asymmetrical zipper"
```

### 👖 **Lower Body Inspirations**
```
💼 Professional: "High-waisted charcoal trousers with creased front and tapered fit"
👗 Elegant: "A flowing midi skirt in floral print with pleated details"
👖 Casual: "Distressed blue jeans with rolled cuffs and vintage wash"
🏃 Athletic: "High-performance leggings in deep purple with mesh panels"
🩳 Summer: "Linen shorts in cream color with drawstring waist"
```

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

### 🎨 **Process Try-On**
```http
POST /api/tryon/process
Content-Type: application/json

Body: {
  "image_path": "path/to/image.jpg",
  "region": "upper_body",
  "prompt": "A red sweater",
  "negative_prompt": "blurry, low quality",
  "steps": 20,
  "guidance_scale": 7.5
}

Response: {
  "result_path": "path/to/result.jpg",
  "mask_path": "path/to/mask.jpg",
  "processing_time": 45.2,
  "status": "success"
}
```

### 👁️ **Preview Mask**
```http
GET /api/tryon/mask-preview?image_path=<path>&region=<region>

Response: {
  "mask_preview_path": "path/to/preview.jpg",
  "region_detected": true,
  "confidence": 0.95
}
```

---

## 💡 Pro Tips for Best Results

### 📸 **Optimal Image Guidelines**

| ✅ **Best Practices** | ❌ **Avoid** |
|----------------------|-------------|
| Clear, well-lit photos | Dark or shadowy images |
| Face camera directly | Profile or angled shots |
| Wear fitted clothing | Oversized, baggy clothes |
| Simple backgrounds | Busy, cluttered backgrounds |
| High resolution (512px+) | Very small images |
| Good contrast | Similar colors to background |

### ✍️ **Prompt Writing Mastery**

```bash
# 🎯 Structure: [Item] + [Color] + [Material] + [Style] + [Details]
Example: "A fitted black blazer in wool with silver buttons and peak lapels"

# 🎨 Use Fashion Terminology
✅ "tailored", "oversized", "cropped", "high-waisted"
❌ "big", "small", "nice", "pretty"

# 🔧 Specify Materials
✅ "cotton", "denim", "silk", "leather", "wool"
❌ "fabric", "material", "cloth"

# 🎭 Add Style Context
✅ "business casual", "vintage inspired", "streetwear style"
❌ "fashionable", "trendy", "stylish"
```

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

---

## 🔮 Roadmap & Future Enhancements

### 🎯 **Version 2.0 Goals**

- [ ] **👥 Multi-Person Support**: Try-on for multiple people in one image
- [ ] **🎨 Custom Mask Drawing**: Manual region selection interface
- [ ] **📦 Batch Processing**: Multiple images and prompts simultaneously
- [ ] **🎭 Style Transfer**: Apply existing clothing styles to new items
- [ ] **🤖 3D Pose Integration**: Better body understanding and fitting
- [ ] **📱 Mobile App**: Native iOS and Android applications
- [ ] **🔄 Real-time Processing**: Webcam-based live try-on experience

### 🛠️ **Technical Improvements**

- [ ] **⚡ Model Optimization**: Faster inference with quantization
- [ ] **🎯 Better Segmentation**: Advanced body part detection
- [ ] **🎨 Enhanced Quality**: Higher resolution outputs (1024x1024)
- [ ] **💾 Database Integration**: User profiles and history tracking
- [ ] **🔐 Authentication**: User accounts and saved preferences
- [ ] **☁️ Cloud Deployment**: Scalable cloud infrastructure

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
