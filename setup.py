#!/usr/bin/env python3
"""
Setup script for the Meme Detector project
"""

import subprocess
import sys
import os
import platform

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"ERROR: Python 3.7+ required. Current version: {version.major}.{version.minor}")
        return False
    print(f"Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def install_requirements():
    """Install required packages from requirements.txt"""
    try:
        print("Installing dependencies from requirements.txt...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Error installing dependencies: {e}")
        print("Try running: pip install --upgrade pip")
        return False
    except FileNotFoundError:
        print("ERROR: pip not found. Please install pip first.")
        return False

def check_images():
    """Check if required meme images exist"""
    required_images = ['blank.jpg', 'mouth.jpg']
    missing_images = []
    
    for image in required_images:
        if not os.path.exists(image):
            missing_images.append(image)
    
    if missing_images:
        print(f"ERROR: Missing required images: {', '.join(missing_images)}")
        print("Please make sure these image files are in the project directory.")
        return False
    else:
        print("All required images found!")
        return True

def check_camera():
    """Check if camera is available"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            cap.release()
            print("Camera access available")
            return True
        else:
            print("WARNING: Camera not accessible (may be in use by another application)")
            return False
    except ImportError:
        print("WARNING: OpenCV not available yet (will be installed)")
        return True
    except Exception as e:
        print(f"WARNING: Camera check failed: {e}")
        return True

def test_imports():
    """Test if all required modules can be imported"""
    try:
        import cv2
        import mediapipe
        import numpy
        print("All required modules can be imported")
        return True
    except ImportError as e:
        print(f"ERROR: Import error: {e}")
        return False

def main():
    """Main setup function"""
    print("Meme Detector Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Check images first
    if not check_images():
        return False
    
    # Install dependencies
    print("\nInstalling dependencies...")
    if not install_requirements():
        return False
    
    # Test imports
    print("\nTesting imports...")
    if not test_imports():
        return False
    
    # Check camera (optional)
    print("\nChecking camera access...")
    check_camera()
    
    print("\nSetup complete!")
    print("\nTo run the meme detector:")
    print("   python3 meme_detector.py")
    print("\nOr on some systems:")
    print("   python meme_detector.py")
    print("\nPress 'q' in the application window to quit.")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

