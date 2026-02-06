"""
MoveNet Pose Detection Integration
Optional enhancement for detecting human poses and actions
Install: pip install tensorflow@>=2.13 tensorflow-hub

Run this as a separate service or integrate into backend.py
"""

import tensorflow_hub as hub
import tensorflow as tf
import numpy as np
from PIL import Image
import json

# Load MoveNet model (single pose - faster)
MODEL_URL = "https://tfhub.dev/google/movenet/singlepose/lightning/4"
movenet = hub.load(MODEL_URL)
movenet_fn = movenet.signatures['serving_default']

# Keypoint names from COCO
KEYPOINT_NAMES = [
    'nose', 'left_eye', 'right_eye', 'left_ear', 'right_ear',
    'left_shoulder', 'right_shoulder', 'left_elbow', 'right_elbow',
    'left_wrist', 'right_wrist', 'left_hip', 'right_hip',
    'left_knee', 'right_knee', 'left_ankle', 'right_ankle'
]

def load_image(image_path):
    """Load and prepare image for MoveNet"""
    img = tf.io.read_file(image_path)
    img = tf.image.decode_jpeg(img, channels=3)
    img = tf.image.resize_with_pad(img, 384, 384)
    img = tf.cast(img, tf.int32)
    return img

def detect_pose(image_path):
    """Detect human pose in an image"""
    img = load_image(image_path)
    outputs = movenet_fn(tf.expand_dims(img, axis=0))
    keypoints = outputs['output_0'].numpy()[0, 0, :, :]
    
    poses = []
    for i, (y, x, conf) in enumerate(keypoints):
        if conf > 0.3:  # Confidence threshold
            poses.append({
                'keypoint': KEYPOINT_NAMES[i],
                'x': float(x),
                'y': float(y),
                'confidence': float(conf)
            })
    
    return poses

def infer_action(poses):
    """Infer human action from pose keypoints"""
    if not poses:
        return "No person detected"
    
    pose_dict = {p['keypoint']: (p['x'], p['y'], p['confidence']) for p in poses}
    
    # Check if hands are raised (wrists higher than shoulders)
    if 'left_wrist' in pose_dict and 'left_shoulder' in pose_dict:
        lw_y = pose_dict['left_wrist'][1]
        ls_y = pose_dict['left_shoulder'][1]
        if lw_y < ls_y - 0.15:
            return "raising hand"
    
    # Check if standing with good posture
    if 'left_hip' in pose_dict and 'left_knee' in pose_dict:
        lh_y = pose_dict['left_hip'][1]
        lk_y = pose_dict['left_knee'][1]
        if lh_y < lk_y:
            # Hip is higher than knee = standing
            return "standing"
    
    # Check if sitting
    if 'left_hip' in pose_dict and 'left_knee' in pose_dict:
        lh_y = pose_dict['left_hip'][1]
        lk_y = pose_dict['left_knee'][1]
        if lh_y > lk_y - 0.1:
            return "sitting"
    
    return "in neutral pose"

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        poses = detect_pose(image_path)
        action = infer_action(poses)
        
        result = {
            'image': image_path,
            'action': action,
            'keypoints': poses
        }
        
        print(json.dumps(result, indent=2))
    else:
        print("Usage: python movenet_integration.py <image_path>")
