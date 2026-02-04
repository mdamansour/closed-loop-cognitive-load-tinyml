"""
FACE + BLINK DETECTION
Detects faces and tracks blinks in DMD videos using OpenCV Haar Cascades.
Blink rate is a key cognitive load indicator.
"""

import cv2
import sys
from pathlib import Path

def detect_faces_and_blinks(video_path):
    """
    Detect faces and count blinks in a video file.
    
    HOW IT WORKS:
    1. Detects faces using Haar Cascade
    2. Detects eyes within each face
    3. Tracks eye presence/absence to detect blinks
    4. Counts blinks and calculates blink rate
    
    BLINK DETECTION LOGIC:
    - Eyes detected = open
    - Eyes not detected = closed
    - Closed → Open transition = 1 blink
    
    COGNITIVE LOAD INDICATORS:
    - High blink rate (>20/min) = fatigue/stress
    - Low blink rate (<10/min) = intense concentration
    - Normal = 15-20 blinks/min
    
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
    duration_seconds = total_frames / fps if fps > 0 else 0
    
    print(f"Video: {width}x{height} @ {fps}fps")
    print(f"Duration: {duration_seconds:.1f} seconds ({total_frames} frames)")
    print(f"\nPress 'q' to quit\n")
    
    # Load Haar Cascade classifiers
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    eye_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_eye.xml'
    )
    
    frame_count = 0
    blink_count = 0
    eyes_were_closed = False
    eyes_open_frames = 0
    eyes_closed_frames = 0
    
    while True:
        # Read next frame
        ret, frame = cap.read()
        
        if not ret:
            break  # End of video
        
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # FACE DETECTION
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        
        eyes_detected_this_frame = False
        
        # Process each detected face
        for (x, y, w, h) in faces:
            # Draw green rectangle around face
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            
            # Extract face region for eye detection
            face_gray = gray[y:y+h, x:x+w]
            face_color = frame[y:y+h, x:x+w]
            
            # EYE DETECTION within face region
            eyes = eye_cascade.detectMultiScale(face_gray, scaleFactor=1.1, minNeighbors=5)
            
            # Draw rectangles around detected eyes
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(face_color, (ex, ey), (ex+ew, ey+eh), (255, 0, 0), 2)
            
            # Consider eyes "open" if at least 2 eyes detected (both eyes)
            if len(eyes) >= 2:
                eyes_detected_this_frame = True
        
        # BLINK DETECTION LOGIC
        # Blink = transition from eyes closed to eyes open
        if eyes_detected_this_frame:
            eyes_open_frames += 1
            if eyes_were_closed:
                # Transition: closed → open = BLINK!
                blink_count += 1
                eyes_were_closed = False
        else:
            eyes_closed_frames += 1
            eyes_were_closed = True
        
        # Calculate blink rate (blinks per minute)
        elapsed_seconds = frame_count / fps if fps > 0 else 1
        blink_rate = (blink_count / elapsed_seconds) * 60 if elapsed_seconds > 0 else 0
        
        # Determine cognitive load based on blink rate
        if blink_rate > 20:
            load_status = "HIGH (Fatigued/Stressed)"
            status_color = (0, 0, 255)  # Red
        elif blink_rate < 10:
            load_status = "HIGH (Concentrated)"
            status_color = (0, 165, 255)  # Orange
        else:
            load_status = "NORMAL"
            status_color = (0, 255, 0)  # Green
        
        # Display info overlay
        y_offset = 30
        cv2.putText(frame, f"Frame: {frame_count}/{total_frames}", 
                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        y_offset += 30
        cv2.putText(frame, f"Blinks: {blink_count} | Rate: {blink_rate:.1f}/min", 
                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        y_offset += 30
        cv2.putText(frame, f"Cognitive Load: {load_status}", 
                   (10, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 2)
        
        # Show frame
        cv2.imshow('Blink Detection', frame)
        
        frame_count += 1
        
        # Print progress every 30 frames
        if frame_count % 30 == 0:
            print(f"Frame {frame_count}/{total_frames} | Blinks: {blink_count} | Rate: {blink_rate:.1f}/min")
        
        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\nStopped by user")
            break
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    
    # Final calculations
    total_seconds = frame_count / fps if fps > 0 else 1
    final_blink_rate = (blink_count / total_seconds) * 60
    
    # Summary
    print(f"\n{'='*60}")
    print(f"BLINK DETECTION SUMMARY:")
    print(f"  Duration: {total_seconds:.1f} seconds")
    print(f"  Total blinks: {blink_count}")
    print(f"  Blink rate: {final_blink_rate:.1f} blinks/min")
    print(f"  Eyes open frames: {eyes_open_frames}")
    print(f"  Eyes closed frames: {eyes_closed_frames}")
    print(f"\n  COGNITIVE LOAD ASSESSMENT:")
    if final_blink_rate > 20:
        print(f"    HIGH - Fatigue/Stress detected ({final_blink_rate:.1f} > 20)")
    elif final_blink_rate < 10:
        print(f"    HIGH - Intense concentration ({final_blink_rate:.1f} < 10)")
    else:
        print(f"    NORMAL - Balanced state (10-20 range)")
    print(f"{'='*60}\n")
    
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
    
    success = detect_faces_and_blinks(video_file)
    sys.exit(0 if success else 1)
