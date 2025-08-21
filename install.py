#!/usr/bin/env python3
"""
Installation script for Virtual Try-On App
Handles PyTorch version compatibility issues
"""

import subprocess
import sys
import platform
import os

def get_system_info():
    """Get system information"""
    system = platform.system()
    python_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    
    print(f"System: {system}")
    print(f"Python: {python_version}")
    print(f"Architecture: {platform.machine()}")
    
    return system, python_version

def install_pytorch_cpu():
    """Install CPU-only PyTorch (more compatible)"""
    print("📦 Installing PyTorch (CPU version for compatibility)...")
    
    commands = [
        [sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
        [sys.executable, "-m", "pip", "install", "torch", "torchvision", "--index-url", "https://download.pytorch.org/whl/cpu"]
    ]
    
    for cmd in commands:
        try:
            subprocess.check_call(cmd)
        except subprocess.CalledProcessError as e:
            print(f"Error running {' '.join(cmd)}: {e}")
            return False
    
    return True

def install_basic_requirements():
    """Install basic requirements without PyTorch"""
    print("📦 Installing basic requirements...")
    
    basic_requirements = [
        "streamlit>=1.28.0",
        "fastapi>=0.104.0", 
        "uvicorn>=0.24.0",
        "python-multipart>=0.0.6",
        "Pillow>=10.0.0",
        "opencv-python>=4.8.0",
        "numpy>=1.24.0",
        "requests>=2.31.0",
        "python-dotenv>=1.0.0",
        "pydantic>=2.5.0",
        "aiofiles>=23.2.0"
    ]
    
    for package in basic_requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        except subprocess.CalledProcessError as e:
            print(f"Warning: Failed to install {package}: {e}")
    
    return True

def install_ai_requirements():
    """Install AI-related requirements"""
    print("📦 Installing AI requirements...")
    
    ai_requirements = [
        "transformers>=4.35.0",
        "diffusers>=0.21.0",
        "accelerate>=0.24.0"
    ]
    
    for package in ai_requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        except subprocess.CalledProcessError as e:
            print(f"Warning: Failed to install {package}: {e}")
    
    # Try to install rembg
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "rembg>=2.0.50"])
        print("✅ RemBG installed successfully")
    except subprocess.CalledProcessError:
        print("⚠️ RemBG installation failed (optional)")
    
    return True

def test_installation():
    """Test if key packages can be imported"""
    print("🧪 Testing installation...")
    
    test_packages = [
        ("streamlit", "Streamlit"),
        ("PIL", "Pillow"), 
        ("cv2", "OpenCV"),
        ("numpy", "NumPy"),
        ("torch", "PyTorch"),
        ("transformers", "Transformers"),
        ("diffusers", "Diffusers")
    ]
    
    failed = []
    for package, name in test_packages:
        try:
            __import__(package)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name}")
            failed.append(name)
    
    return len(failed) == 0, failed

def main():
    """Main installation function"""
    print("🚀 Virtual Try-On App Installation")
    print("=" * 50)
    
    # Get system info
    system, python_version = get_system_info()
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    
    print("\n📦 Starting installation...")
    
    # Step 1: Install basic requirements
    if not install_basic_requirements():
        print("❌ Failed to install basic requirements")
        return False
    
    # Step 2: Install PyTorch (CPU version for compatibility)
    if not install_pytorch_cpu():
        print("❌ Failed to install PyTorch")
        return False
    
    # Step 3: Install AI requirements
    if not install_ai_requirements():
        print("⚠️ Some AI requirements failed to install")
    
    # Step 4: Test installation
    success, failed = test_installation()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 Installation completed successfully!")
        print("\n📋 Next steps:")
        print("1. Update .env file with your Hugging Face token")
        print("2. Run: streamlit run streamlit_app_safe.py")
        print("   OR")
        print("   Run: python main.py")
    else:
        print(f"⚠️ Installation completed with some issues: {', '.join(failed)}")
        print("\n🔧 You can still run the basic version:")
        print("   streamlit run streamlit_app_safe.py")
    
    print("\n💡 Note: The first run will download AI models (~5GB)")
    print("For better performance, consider using a GPU-enabled environment")
    
    return True

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚡ Installation cancelled by user")
    except Exception as e:
        print(f"\n❌ Installation failed: {e}")
        sys.exit(1)
