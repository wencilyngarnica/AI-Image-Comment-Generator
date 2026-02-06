# Backend Setup Guide - Enhanced with Pose Detection

## Installation

### Basic Setup (Claude API only)
```bash
pip install flask flask-cors anthropic python-dotenv
```

### With Pose Detection (Optional - Recommended)
```bash
pip install flask flask-cors anthropic python-dotenv tensorflow tensorflow-hub
```

Pose detection adds human action recognition (standing, sitting, raising hand) to enhance comments.

## Environment Configuration

1. Create a `.env` file in the project root:
```
ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE
```

2. Get your API key from [Anthropic Console](https://console.anthropic.com/)

## Running the Server

```bash
python backend.py
```

Server runs on `http://localhost:5000`

Output will show:
```
✓ Pose detection available
 * Running on http://localhost:5000
```

Or without pose detection:
```
⚠ Pose detection not available (install: pip install tensorflow tensorflow-hub)
 * Running on http://localhost:5000
```

## API Endpoints

### POST /api/generate-comments
Generate enhanced comments using Claude AI with optional pose detection

**Request:**
```json
{
  "objects": ["person", "dog", "tree"],
  "colors": ["#4CAF50", "#87CEEB"],
  "scene_description": "Person walking a dog in a park",
  "image_size": "1920x1080",
  "mood": "warm",
  "image": "<base64_image_data>"
}
```

**Response:**
```json
{
  "success": true,
  "comments": [
    "What a beautiful day for a walk!",
    "That dog looks so happy!",
    "The natural colors are stunning"
  ],
  "model": "claude-3-5-sonnet",
  "action_detected": "walking",
  "pose_detection_used": true
}
```

### GET /api/health
Check server status and capabilities

**Response:**
```json
{
  "status": "ok",
  "pose_detection_available": true
}
```

### GET /api/models
Get available models and capabilities

**Response:**
```json
{
  "models": ["claude-3-5-sonnet-20241022"],
  "capabilities": {
    "comment_generation": true,
    "pose_detection": true
  }
}
```

## Features

### Comment Generation
- Uses Claude 3.5 Sonnet for human-like comments
- Accepts mood context (warm, cool, natural)
- References detected objects and colors
- Generates 3-4 varied comments per request
- Integrates with pose detection when available

### Pose Detection (Optional)
- Detects human poses using Google's MoveNet model
- Identifies actions: standing, sitting, raising hand
- First load downloads ~5MB model
- Adds action context to Claude prompts
- Gracefully degrades if TensorFlow not installed

## Troubleshooting

### "ANTHROPIC_API_KEY not set"
- Ensure `.env` file exists with valid API key
- Check that `.env` is in the project root directory
- API keys start with `sk-ant-`

### Pose detection not available
- Install TensorFlow: `pip install tensorflow tensorflow-hub`
- First load will download MoveNet model (~5MB)
- Server continues to work without pose detection
- Check health endpoint: `curl http://localhost:5000/api/health`

### "ModuleNotFoundError: No module named 'tensorflow'"
- Run: `pip install tensorflow tensorflow-hub`
- May take 2-3 minutes to install
- Requires 500MB+ disk space for TensorFlow

### CORS errors in frontend
- Flask-CORS is configured to allow all origins
- For production, update `CORS(app)` in backend.py to specific domains
- Example: `CORS(app, origins=["https://yourdomain.com"])`

### API rate limits
- Claude API has usage limits based on your plan
- Check [Anthropic Console](https://console.anthropic.com/account/usage) for current usage
- 100 requests/minute free tier by default
- Upgrade plan for higher limits

## Frontend Integration

To call this backend from the frontend, the JavaScript fetch code would look like:

```javascript
async function enhanceCommentWithClaude(objects, colors, scene, mood, imageBase64) {
  try {
    const response = await fetch('http://localhost:5000/api/generate-comments', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        objects,
        colors,
        scene_description: scene,
        image_size: `${imageElement.width}x${imageElement.height}`,
        mood,
        image: imageBase64
      })
    });
    
    const data = await response.json();
    if (data.success) {
      console.log('Enhanced comments:', data.comments);
      console.log('Action detected:', data.action_detected);
    }
  } catch (error) {
    console.log('Backend unavailable - using client-side comments');
  }
}
```
