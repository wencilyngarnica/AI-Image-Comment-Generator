# 🤖 AI Image Comment Generator

A sophisticated web application that analyzes uploaded images and generates engaging, human-like comments using machine learning and AI APIs.

## ✨ Features

### Core Capabilities
- **📸 Object Detection** - Identifies 80+ COCO objects with confidence scores (YOLO-based via TensorFlow.js)
- **🎨 Color Analysis** - Extracts 3-color palettes using k-means clustering with color naming
- **💬 Human-like Comments** - Generates conversational comments with mood-aware variations
- **🔍 Scene Understanding** - Detects spatial relationships (e.g., "person holding umbrella")
- **📊 Analytics** - Displays object counts, confidence scores, and color composition

### Advanced Features
- **🏷️ Bounding Boxes** - Toggleable visual detection with confidence labels on canvas overlay
- **📥 Batch Upload** - Process multiple images with progress tracking
- **📤 Export** - JSON, CSV, or clipboard formats with full analysis data
- **🌙 Dark Mode** - Eye-friendly UI theme with persistent storage
- **📜 History Panel** - View and reload previous analyses (up to 50 stored)
- **⚙️ PWA Support** - Install as standalone app; offline functionality via Service Worker
- **🤸 Pose Detection** (Optional) - Detects human actions (standing, sitting, raising hand) via MoveNet
- **🧠 Claude API Integration** (Optional) - Enhanced comments using Anthropic's Claude 3.5 Sonnet

## 🚀 Quick Start

### 1. Basic Usage (No Setup Required)
```bash
# Start a simple HTTP server
python -m http.server 8000

# Open http://localhost:8000 in your browser
```

**Fully functional** - All features work client-side! No backend needed.

### 2. With Claude API Backend (Optional)
For AI-enhanced comments:

```bash
# Install dependencies
pip install flask flask-cors anthropic python-dotenv

# Create .env file
echo "ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE" > .env

# Start backend server (separate terminal)
python backend.py

# Now the app will call the backend for comment enhancement
```

### 3. With Pose Detection (Optional)
For human action recognition:

```bash
# Install dependencies (includes pose detection)
pip install flask flask-cors anthropic python-dotenv tensorflow tensorflow-hub

# Start backend
python backend.py

# Pose detection automatically enabled if TensorFlow available
```

## 📁 Project Structure

```
.
├── index.html                 # Main web application (~1450 lines)
├── backend.py                 # Flask API server for Claude + pose detection
├── sw.js                      # Service Worker for offline caching
├── manifest.json              # PWA app manifest
├── movenet_integration.py     # Standalone pose detection module
├── BACKEND_SETUP.md           # Backend installation guide
├── BACKEND_SETUP_ENHANCED.md  # Enhanced setup with pose detection
└── README.md                  # This file
```

## 🎯 Workflow

### Frontend Analysis (Always Works)
1. Upload image → Runs COCO-SSD object detection (TensorFlow.js)
2. Extracts 3-color palette via k-means clustering
3. Detects spatial relationships between objects
4. Generates mood-aware comments client-side
5. Displays results with analytics & optional bounding boxes

### Backend Enhancement (Optional)
6. Converts image to base64
7. Calls `/api/generate-comments` endpoint
8. Claude API refines comments with context
9. MoveNet detects human pose and actions
10. Enhanced comments displayed with action metadata

## 🔧 Configuration

### Comment Mood Options
- **Warm**: Enthusiastic, excited tone with emojis
- **Cool**: Professional, analytical tone
- **Natural**: Conversational, friendly tone

### Display Settings
- **Theme**: Light/Dark mode toggle (persisted in localStorage)
- **Bounding Boxes**: Show/hide detection visualization
- **Confidence Threshold**: COCO-SSD uses internal threshold (~0.5)

### Export Formats
- **JSON**: Full metadata (predictions, colors, comments, timestamp)
- **CSV**: Objects and comments in spreadsheet format
- **Clipboard**: Quick share of comments as formatted text

## 📊 Technical Stack

### Frontend
- **TensorFlow.js** 3.20.0 - Client-side ML
- **COCO-SSD** 2.2.2 - Object detection model
- **HTML5 Canvas** - Bounding box visualization
- **localStorage/IndexedDB** - Data persistence
- **Service Worker** - Offline support & PWA

### Backend (Optional)
- **Flask** - Python web framework
- **Anthropic Claude 3.5 Sonnet** - AI comment generation
- **TensorFlow + TensorFlow Hub** - Pose detection via MoveNet
- **Python-dotenv** - Environment configuration

### Models
| Model | Size | Purpose |
|-------|------|---------|
| COCO-SSD | 15 MB | Object detection (80 COCO classes) |
| MoveNet | 5 MB | Human pose estimation (17 keypoints) |
| Claude 3.5 Sonnet | API | Comment generation & enhancement |

## 📈 Capabilities & Limitations

### What It Can Do ✅
- Detect common objects, people, animals, vehicles
- Identify colors and color harmony
- Recognize person-object relationships (carrying, riding, etc.)
- Generate varied comments based on scene context
- Work completely offline (core features)
- Export analysis results
- Store history of analyses
- Detect human poses and actions

### What It Can't Do ❌
- Identify specific individuals (privacy by design)
- Detect emotions/expressions in faces (not trained)
- Perform image classification (not object localization)
- Read text in images (no OCR)
- Detect arbitrary relationships beyond spatial proximity
- Work with very small or unclear images

## 🔒 Privacy & Security

- **No Data Collection**: All analysis happens locally in your browser
- **No Uploads Required**: Images never leave your device (unless you call Claude API)
- **Optional API**: Claude integration is opt-in; app works perfectly without it
- **Service Worker**: Caches assets for offline use, doesn't track activity
- **localStorage**: Only stores theme preference and analysis history

## 🐛 Troubleshooting

### "AI model is still loading"
- TensorFlow.js and COCO-SSD load from CDN (~20MB)
- Takes 2-3 seconds on first page load
- Wait a few seconds before uploading images

### Bounding boxes not showing
- Check "Show Bounding Boxes" checkbox
- Ensure detection ran successfully
- Try a different image with clearer objects

### Backend not connecting
- Ensure `python backend.py` is running on port 5000
- Check that `.env` has valid `ANTHROPIC_API_KEY`
- App continues to work without backend (optional feature)

### "No module named tensorflow"
- Install with: `pip install tensorflow tensorflow-hub`
- Requires ~500MB disk space
- Takes 2-3 minutes to install

### Pose detection not working
- Ensure TensorFlow installed: `pip install tensorflow tensorflow-hub`
- Check server logs for "Pose detection available" message
- Works best with clear full-body images

### File size limits
- Images up to 50MB supported (browser dependent)
- Recommended: < 10MB for faster processing

## 📝 Usage Examples

### Example 1: Simple Object Detection
1. Upload a photo of your dog
2. System detects: "dog", "person", "grass", "tree"
3. Extracts colors: Green #4CAF50, Blue #87CEEB, Brown #8B4513
4. Generates comments like:
   - "Your pup is adorable! 🐕"
   - "Such a beautiful outdoor scene!"
   - "Love how happy the dog looks"

### Example 2: Batch Analysis with Export
1. Select 5 photos from your camera roll
2. Click "Analyze Multiple"
3. System analyzes each image (~5 seconds each)
4. Export results as JSON to use in other tools
5. View history to compare analyses

### Example 3: Dark Mode Usage
1. Click moon icon (top-right)
2. UI switches to dark theme
3. Theme persists across page reloads
4. Use at night for better visibility

## 🚀 Deployment

### Development
```bash
python -m http.server 8000
# Opens http://localhost:8000
```

### Production (with backend)
```bash
# Frontend: Deploy index.html to web server or CDN
# Backend: Use gunicorn for production deployment
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend:app
```

### Docker (Optional)
```dockerfile
FROM python:3.11-slim
RUN pip install flask flask-cors anthropic python-dotenv tensorflow tensorflow-hub
COPY backend.py .
CMD ["python", "backend.py"]
```

## 📊 Performance Metrics

| Operation | Time | Notes |
|-----------|------|-------|
| Page Load | 2-3s | First load (CDN downloads) |
| Model Load | 1-2s | TensorFlow.js + COCO-SSD |
| Image Analysis | 0.5-1s | Object detection + color extraction |
| Claude API Call | 2-5s | Depends on network latency |
| Pose Detection | 1-2s | MoveNet model inference |

## 📚 API Reference

See [BACKEND_SETUP_ENHANCED.md](BACKEND_SETUP_ENHANCED.md) for:
- `/api/generate-comments` - POST endpoint for comment generation
- `/api/health` - GET health check
- `/api/models` - GET available models

## 🎓 Learning Resources

### How COCO-SSD Works
COCO-SSD is a single-shot multi-box detector trained on 80 object classes from the COCO dataset. It's fast (~100ms per image) and accurate enough for general-purpose detection.

### Color Extraction via K-means
K-means clustering finds the 3 most representative colors in an image by iteratively grouping similar pixels. We use 8 iterations and sample 800 pixels for speed.

### Pose Detection via MoveNet
MoveNet detects 17 body keypoints (joints) using a lightweight neural network. Actions are inferred from keypoint positions (e.g., wrist height relative to shoulder indicates "raising hand").

### Mood Detection
Comments vary by dominant color temperature:
- **Warm** (reds/oranges): Enthusiastic greeting
- **Cool** (blues/purples): Professional tone
- **Natural** (greens/grays): Friendly tone

## 🤝 Contributing

This is a demonstration project. To extend it:

1. **Add more detection models**: Replace COCO-SSD with YOLOv8, EfficientDet
2. **Enhance color naming**: Use more sophisticated color spaces (LAB, HSL)
3. **Improve relationships**: Add angle detection for more precise spatial relationships
4. **Multi-language**: Translate comments using translation API
5. **Custom models**: Train custom COCO-SSD for domain-specific objects

## 📄 License

Open source. Use freely for personal and commercial projects.

## 🙏 Acknowledgments

- **TensorFlow.js** - Google's JavaScript ML library
- **COCO Dataset** - Microsoft's object detection dataset
- **MoveNet** - Google's pose detection model
- **Anthropic Claude** - State-of-the-art language model
- **Font Awesome** - Icon library

---

**Made with ❤️ for image understanding and AI exploration**
