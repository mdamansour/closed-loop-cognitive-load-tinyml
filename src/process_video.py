"""
FACE DETECTION ONLY
Detects faces in DMD videos frame-by-frame using OpenCV Haar Cascades.
"""

import cv2
import sys
from pathlib import Path

def detect_faces_in_video(video_path):
    """
    Detect faces in a video file and display results.
    
    HOW IT WORKS:
    1. Opens video file
    2. Reads frame by frame
    3. Converts each frame to grayscale (faster processing)
    4. Uses Haar Cascade classifier to find faces
    5. Draws green boxes around detected faces
    6. Shows live preview
    
    Args:
        video_path: Path to video file
    """
    print(f"Opening video: {video_path}\n")
    
    # Open video file
    cap = cv2.VideoCapture(str(video_path))
    
    if not cap.isOpened():
        print(f"ERROR: Cannot open video: {video_path}")
        return False
    
    # Get video info
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"Video: {width}x{height} @ {fps}fps")
    print(f"Total frames: {total_frames}")
    print(f"\nPress 'q' to quit\n")
    
    # Load Haar Cascade face detector (pre-trained model from OpenCV)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    frame_count = 0
    total_faces = 0
    
    while True:
        # Read next frame
        ret, frame = cap.read()
        
        if not ret:
            break  # End of video
        
        # Convert to grayscale (Haar Cascade works on grayscale)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # FACE DETECTION: Find all faces in this frame
        # scaleFactor: how much image size is reduced at each scale (1.1 = 10% reduction)
        # minNeighbors: how many neighbors each rectangle should have (higher = fewer false positives)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        
        # Draw green rectangle around each detected face
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Display frame info
        cv2.putText(frame, f"Frame {frame_count}/{total_frames} | Faces: {len(faces)}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Show frame
        cv2.imshow('Face Detection', frame)
        
        # Count faces
        total_faces += len(faces)
        frame_count += 1
        
        # Print progress every 30 frames
        if frame_count % 30 == 0:
            print(f"Processed {frame_count}/{total_frames} frames...")
        
        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\nStopped by user")
            break
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    # Summary
    print(f"\n{'='*50}")
    print(f"SUMMARY:")
    print(f"  Frames processed: {frame_count}")
    print(f"  Total faces detected: {total_faces}")
    print(f"  Average faces per frame: {total_faces/frame_count:.2f}")
    print(f"{'='*50}\n")
    
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python process_video.py <video_file>")
        print("Example: python process_video.py dmd_video.mp4")
        sys.exit(1)
    
    video_file = Path(sys.argv[1])
    
    if not video_file.exists():
        print(f"ERROR: File not found: {video_file}")
        sys.exit(1)
    
    success = detect_faces_in_video(video_file)
    sys.exit(0 if success else 1)
