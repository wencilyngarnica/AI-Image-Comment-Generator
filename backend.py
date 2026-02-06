#!/usr/bin/env python3
"""
Backend API for AI Image Comment Generator
Provides Claude API integration for enhanced comment generation
Install: pip install flask anthropic python-dotenv
Run: python backend.py
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import anthropic
import os
from dotenv import load_dotenv
import base64

load_dotenv()

app = Flask(__name__)
CORS(app)

ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')
if not ANTHROPIC_API_KEY:
    raise ValueError("ANTHROPIC_API_KEY not set. Create a .env file with your API key.")

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

# Try to import pose detection (optional)
try:
    import tensorflow_hub as hub
    import tensorflow as tf
    MODEL_URL = "https://tfhub.dev/google/movenet/singlepose/lightning/4"
    movenet = hub.load(MODEL_URL)
    movenet_fn = movenet.signatures['serving_default']
    POSE_DETECTION_AVAILABLE = True
    print("✓ Pose detection available")
except ImportError:
    POSE_DETECTION_AVAILABLE = False
    print("⚠ Pose detection not available (install: pip install tensorflow tensorflow-hub)")

KEYPOINT_NAMES = [
    'nose', 'left_eye', 'right_eye', 'left_ear', 'right_ear',
    'left_shoulder', 'right_shoulder', 'left_elbow', 'right_elbow',
    'left_wrist', 'right_wrist', 'left_hip', 'right_hip',
    'left_knee', 'right_knee', 'left_ankle', 'right_ankle'
]

def detect_pose_from_image(image_data):
    """Detect human pose from base64 image data"""
    if not POSE_DETECTION_AVAILABLE:
        return None
    
    try:
        # Decode base64 image
        img_bytes = base64.b64decode(image_data)
        img = tf.io.decode_image(img_bytes, channels=3)
        img_resized = tf.image.resize_with_pad(img, 384, 384)
        img_int = tf.cast(img_resized, tf.int32)
        
        # Run pose detection
        outputs = movenet_fn(tf.expand_dims(img_int, axis=0))
        keypoints = outputs['output_0'].numpy()[0, 0, :, :]
        
        poses = []
        for i, (y, x, conf) in enumerate(keypoints):
            if conf > 0.3:
                poses.append({
                    'keypoint': KEYPOINT_NAMES[i],
                    'x': float(x),
                    'y': float(y),
                    'confidence': float(conf)
                })
        
        return infer_action(poses) if poses else None
    except Exception as e:
        print(f"Pose detection error: {e}")
        return None

def infer_action(poses):
    """Infer human action from pose keypoints"""
    if not poses:
        return None
    
    pose_dict = {p['keypoint']: (p['x'], p['y'], p['confidence']) for p in poses}
    
    # Check if hands are raised
    if 'left_wrist' in pose_dict and 'left_shoulder' in pose_dict:
        lw_y = pose_dict['left_wrist'][1]
        ls_y = pose_dict['left_shoulder'][1]
        if lw_y < ls_y - 0.15:
            return "raising hand"
    
    # Check if standing
    if 'left_hip' in pose_dict and 'left_knee' in pose_dict:
        lh_y = pose_dict['left_hip'][1]
        lk_y = pose_dict['left_knee'][1]
        if lh_y < lk_y:
            return "standing"
        # Check if sitting
        elif lh_y > lk_y - 0.1:
            return "sitting"
    
    return None

@app.route('/api/generate-comments', methods=['POST'])
def generate_comments():
    """
    Enhanced comment generation using Claude API
    
    Request JSON:
    {
        "objects": ["person", "dog", "tree"],
        "colors": ["#4CAF50", "#87CEEB"],
        "scene_description": "Person walking a dog in a park",
        "image_size": "1920x1080",
        "image": "<base64_image_data>",  // optional, for pose detection
        "mood": "warm"  // optional
    }
    """
    try:
        data = request.json
        objects = data.get('objects', [])
        colors = data.get('colors', [])
        scene = data.get('scene_description', '')
        img_size = data.get('image_size', '')
        mood = data.get('mood', 'neutral')
        image_data = data.get('image', None)

        # Detect pose if image provided
        action = None
        pose_context = ""
        if image_data and POSE_DETECTION_AVAILABLE:
            action = detect_pose_from_image(image_data)
            if action:
                pose_context = f"\n- Person Action: {action}"

        prompt = f"""
You are a friendly AI that generates engaging, natural comments about images.

Image Analysis:
- Detected Objects: {', '.join(objects) if objects else 'No objects detected'}
- Dominant Colors: {', '.join(colors) if colors else 'Unknown'}
- Scene: {scene if scene else 'Abstract or unclear scene'}{pose_context}
- Image Size: {img_size if img_size else 'Standard'}
- Mood Tone: {mood}

Generate 3-4 short, friendly, conversational comments about this image that:
1. Feel natural and human-like (not robotic)
2. Reference specific objects or colors detected
3. Vary in tone ({mood} - sometimes enthusiastic, sometimes thoughtful)
4. Could be actual social media comments
5. Are 1-2 sentences each

Format as a JSON array of strings.
"""

        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        response_text = message.content[0].text
        
        # Parse JSON response
        try:
            import json
            # Find JSON array in response
            start = response_text.find('[')
            end = response_text.rfind(']') + 1
            if start != -1 and end > start:
                comments = json.loads(response_text[start:end])
            else:
                comments = [response_text]
        except:
            comments = [response_text]

        return jsonify({
            'success': True,
            'comments': comments,
            'model': 'claude-3-5-sonnet',
            'action_detected': action,
            'pose_detection_used': action is not None
        })

    except anthropic.APIError as e:
        return jsonify({
            'success': False,
            'error': f'API Error: {str(e)}'
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error: {str(e)}'
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'service': 'AI Image Comment Generator Backend'})

@app.route('/api/models', methods=['GET'])
def get_models():
    """Get available models"""
    return jsonify({
        'models': ['claude-3-5-sonnet-20241022', 'claude-3-opus-20240229'],
        'default': 'claude-3-5-sonnet-20241022'
    })

if __name__ == '__main__':
    print("🚀 AI Image Comment Generator Backend")
    print("📝 API available at http://localhost:5000")
    print("🔑 Ensure ANTHROPIC_API_KEY is set in .env")
    print("\nEndpoints:")
    print("  POST /api/generate-comments - Enhanced comment generation")
    print("  GET  /api/health - Health check")
    print("  GET  /api/models - Available models")
    print("\n" + "="*50)
    app.run(debug=True, port=5000)
