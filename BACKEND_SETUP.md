# AI Image Comment Generator - Backend Setup

Install dependencies:
```bash
pip install flask flask-cors anthropic python-dotenv
```

Create `.env` file in the project root:
```
ANTHROPIC_API_KEY=your_actual_api_key_here
```

Run the backend:
```bash
python backend.py
```

The backend will be available at `http://localhost:5000`

## Integration with Frontend

The frontend can now call the backend at `/api/generate-comments` to enhance comments using Claude API.

## API Endpoints

### POST /api/generate-comments
Enhanced comment generation using Claude.

**Request:**
```json
{
  "objects": ["person", "dog"],
  "colors": ["#4CAF50"],
  "scene_description": "Person walking a dog",
  "image_size": "1920x1080"
}
```

**Response:**
```json
{
  "success": true,
  "comments": [
    "What a adorable moment with the dog!",
    "Love the natural outdoor setting."
  ],
  "model": "claude-3-5-sonnet"
}
```

### GET /api/health
Health check endpoint.

### GET /api/models
Get available models.
