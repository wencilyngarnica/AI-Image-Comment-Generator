# 🚀 Quick Start Guide

Get your AI Image Comment Generator running in minutes!

## ⚡ 30-Second Setup (No Backend)

```bash
# Open terminal in project directory
python -m http.server 8000

# Open browser to:
# http://localhost:8000
```

Done! ✅ Fully functional with:
- ✓ Object detection (80+ objects)
- ✓ Color analysis (3-color palettes)
- ✓ Smart comments (mood-aware)
- ✓ Dark mode
- ✓ Batch upload
- ✓ Export (JSON/CSV)
- ✓ History & Analytics
- ✓ Offline support (PWA)

## 5️⃣ Minute Setup (With Claude AI)

### Step 1: Install Python Dependencies
```bash
pip install flask flask-cors anthropic python-dotenv
```

### Step 2: Get Claude API Key
1. Go to https://console.anthropic.com/
2. Create account (free tier available)
3. Get your API key (starts with `sk-ant-`)

### Step 3: Create .env File
Create a file named `.env` in the project folder:
```
ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE
```

### Step 4: Run Backend (Terminal 1)
```bash
python backend.py
```
You should see:
```
✓ Pose detection available
 * Running on http://localhost:5000
```

### Step 5: Run Frontend (Terminal 2)
```bash
python -m http.server 8000
```

### Step 6: Open in Browser
Visit: http://localhost:8000

Now you have:
- ✓ All core features
- ✓ Claude AI enhanced comments
- ✓ MoveNet pose detection
- ✓ Human action recognition

## 📋 What to Test First

1. **Upload an image**
   - Try a photo of a person, animal, or scene
   - Watch detection happen in real-time

2. **View results**
   - See detected objects with confidence scores
   - Read color palette and analysis

3. **Enable bounding boxes**
   - Check "Show Bounding Boxes"
   - See colored rectangles around detected objects

4. **Try dark mode**
   - Click moon icon (top-right)
   - Theme saves automatically

5. **Batch upload**
   - Select 3+ images at once
   - Watch system process them sequentially

6. **Export results**
   - Try JSON download
   - Try CSV for spreadsheet
   - Try clipboard copy

7. **Check history**
   - Click previous analyses in history panel
   - Analyses reload with all original data

8. **Test offline** (if you ran the basic setup)
   - Stop the server (Ctrl+C)
   - Reload the page
   - Bounding boxes and history still work!

## 🔧 Troubleshooting Quick Fixes

### "Connection refused" or "Backend not available"
- Is backend running? Check Terminal 1: `python backend.py`
- Is frontend port different? Adjust URL from localhost:5000 to localhost:YOUR_PORT
- Backend is optional - app works without it

### "AI model still loading"
- First page load downloads 20MB of models from CDN
- Wait 2-3 seconds and try again
- Models only load once, then cached

### "ANTHROPIC_API_KEY not set"
- Did you create `.env` file?
- Is API key correct? (should start with `sk-ant-`)
- Is `.env` in the project root directory?

### "ModuleNotFoundError: No module named 'flask'"
```bash
pip install flask flask-cors anthropic python-dotenv
```

### "ModuleNotFoundError: No module named 'tensorflow'"
```bash
pip install tensorflow tensorflow-hub
```
(This is optional for pose detection)

### Image not loading
- Try a different image format (JPG, PNG recommended)
- Keep image under 10MB for faster processing
- Ensure image has clear subjects

## 📊 Feature Breakdown

### Always Available (No Setup)
| Feature | How It Works |
|---------|-------------|
| **Object Detection** | TensorFlow.js runs in browser |
| **Color Analysis** | K-means clustering on image pixels |
| **Comments** | Generated locally with mood variations |
| **Dark Mode** | CSS theme toggle, saved in localStorage |
| **Export** | Download as JSON or CSV file |
| **History** | Stored in browser's localStorage |
| **Offline** | Service Worker caches everything |

### Backend Enhanced (Optional)
| Feature | Requirement |
|---------|------------|
| **Claude Comments** | Flask + Anthropic API key |
| **Pose Detection** | TensorFlow + MoveNet model |
| **Action Recognition** | Same as pose detection |

## 🎬 Example Usage Scenarios

### Scenario 1: Social Media Content Creator
```
1. Upload photo of outfit
2. App detects clothes, person, background
3. Generates comment: "Love this outfit! The colors are amazing!"
4. Copy to clipboard, paste on Instagram
```

### Scenario 2: Content Moderation Review
```
1. Upload image for review
2. See all detected objects with confidence scores
3. Export JSON with full analysis
4. Share results with team
```

### Scenario 3: Color Palette Inspiration
```
1. Upload inspiration photo
2. View 3-color palette with hex codes
3. Use colors in design project
4. Access offline - color palettes never change
```

### Scenario 4: Batch Content Analysis
```
1. Select 10 product photos
2. System analyzes all automatically
3. Export results to CSV
4. Import into spreadsheet for analysis
```

## 💾 File Sizes (Approximate)

| Component | Size | When Loaded |
|-----------|------|------------|
| index.html | 60 KB | On page load |
| COCO-SSD Model | 15 MB | First time (then cached) |
| TensorFlow.js | 3 MB | First time (then cached) |
| MoveNet Model | 5 MB | If TensorFlow installed (then cached) |
| **Total First Load** | **~20 MB** | One-time download |
| **After Caching** | **~60 KB** | Each subsequent load |

## ⚡ Speed Expectations

| Operation | Time |
|-----------|------|
| Page load (first time) | 2-3 seconds |
| Page load (after caching) | < 1 second |
| Object detection | 0.5-1 second |
| Color analysis | 0.1 second |
| Pose detection | 1-2 seconds |
| Claude comment generation | 2-5 seconds |
| **Total analysis (with Claude)** | **3-8 seconds** |

## 🔗 Links

- **Anthropic Console** (API keys): https://console.anthropic.com/
- **Claude Models** (documentation): https://docs.anthropic.com/
- **TensorFlow.js** (documentation): https://www.tensorflow.org/js
- **Project Files**: See README.md for detailed documentation

## 📞 Need Help?

1. **Check FEATURES_CHECKLIST.md** - Complete feature list and status
2. **Read README.md** - Comprehensive documentation
3. **See BACKEND_SETUP_ENHANCED.md** - API details
4. **Browser Console** (F12) - Shows detailed error messages
5. **Terminal Output** - Backend server logs all requests

## 🎉 You're Ready!

Choose your setup above and get started. The app grows as you add features:
1. ✅ Start with basic setup (works immediately)
2. ➕ Add Claude backend when you want AI comments
3. ➕ Add pose detection for human action recognition

Enjoy! 🚀
