# Meme Detector with MediaPipe

A Python application that uses MediaPipe to detect facial expressions and display memes based on mouth state in real-time.

## Features

- **Real-time camera processing** - Live video feed analysis
- **Facial landmark detection** - Uses MediaPipe face mesh for accurate mouth detection
- **Dual window display** - Camera feed + meme display
- **Customizable memes** - Uses `blank.jpg` for closed mouth and `mouth.jpg` for open mouth
- **Smooth transitions** - History-based smoothing for stable detection

## Quick Start

### Option 1: Automated Setup (Recommended)
```bash
# Clone or download the project
git clone <repository-url>
cd meme-detector

# Run the automated setup
python3 setup.py
```

### Option 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Ensure you have the required images
# - blank.jpg (displayed when mouth is closed)
# - mouth.jpg (displayed when mouth is open)

# Run the application
python3 meme_detector.py
```

## Requirements

- **Python 3.7+** (tested with Python 3.8+)
- **Camera access** (webcam or built-in camera)
- **Required images**: `blank.jpg` and `mouth.jpg` in the project directory

### Dependencies
- `opencv-python==4.8.1.78` - Computer vision and camera handling
- `mediapipe==0.10.8` - Facial landmark detection
- `numpy==1.24.3` - Numerical computations

## Usage

1. **Start the application**:
   ```bash
   python3 meme_detector.py
   # or
   python meme_detector.py
   ```

2. **Two windows will open**:
   - **Camera Feed**: Shows your live camera with status indicators
   - **Meme Display**: Shows the appropriate meme based on your mouth state

3. **Controls**:
   - Press `q` to quit the application
   - Make sure your face is visible in the camera
   - Open/close your mouth to see different memes

## How it Works

1. **Camera Capture**: Captures video frames from your webcam
2. **Face Detection**: MediaPipe detects facial landmarks in real-time
3. **Mouth Analysis**: Calculates mouth opening using specific landmark points
4. **Threshold Detection**: Determines if mouth is open (>100 pixels apart) or closed
5. **Meme Display**: Shows appropriate image based on mouth state

## Troubleshooting

### Common Issues

**Camera not working:**
- Make sure no other applications are using the camera
- Check camera permissions in your system settings
- Try restarting the application

**Dependencies not installing:**
```bash
# Update pip first
pip install --upgrade pip

# Install with specific versions
pip install opencv-python==4.8.1.78 mediapipe==0.10.8 numpy==1.24.3
```

**Images not displaying:**
- Verify `blank.jpg` and `mouth.jpg` are in the project directory
- Check file permissions and image formats (JPG/JPEG)

**Detection too sensitive/not sensitive:**
- Edit `meme_detector.py` line 72: adjust `mouth_open_threshold` value
- Lower value = more sensitive, higher value = less sensitive

**Python version issues:**
- Ensure Python 3.7+ is installed
- Try using `python3` instead of `python`

### Platform-Specific Notes

**macOS:**
- May need to grant camera permissions in System Preferences
- If using Homebrew Python, ensure it's in your PATH

**Windows:**
- Make sure Visual C++ Redistributable is installed
- Use `python` command instead of `python3`

**Linux:**
- Install additional packages: `sudo apt-get install python3-opencv`
- Ensure camera permissions are granted

## Project Structure

```
meme-detector/
├── meme_detector.py    # Main application
├── setup.py           # Automated setup script
├── requirements.txt   # Python dependencies
├── README.md         # This file
├── .gitignore        # Git ignore rules
├── blank.jpg         # Meme for closed mouth
└── mouth.jpg         # Meme for open mouth
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source. See LICENSE file for details.

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Run `python3 setup.py` to verify your setup
3. Open an issue with your system details and error messages

