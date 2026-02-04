"""
Process video files to detect faces and extract cognitive load features.
This is your starting point for video-based facial analysis.
"""

import cv2
import argparse
import sys
from pathlib import Path

def process_video(video_path, output_path=None, show_preview=True):
    """
    Process a video file and detect faces in each frame.
    
    Args:
        video_path: Path to input video file
        output_path: Optional path to save annotated video
        show_preview: Whether to display video while processing
    """
    print(f"Processing video: {video_path}")
    
    # Open video file
    cap = cv2.VideoCapture(str(video_path))
    
    if not cap.isOpened():
        print(f"ERROR: Cannot open video file: {video_path}")
        return False
    
    # Get video properties
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"Video info: {width}x{height} @ {fps}fps, {total_frames} frames")
    
    # Load face detection cascade
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    
    # Setup video writer if output requested
    writer = None
    if output_path:
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        writer = cv2.VideoWriter(str(output_path), fourcc, fps, (width, height))
        print(f"Saving output to: {output_path}")
    
    frame_count = 0
    faces_detected = []
    
    print("\nProcessing frames...")
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            break
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)
        
        # Draw rectangles around detected faces
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, 'Face', (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        # Display info overlay
        info_text = f"Frame: {frame_count}/{total_frames} | Faces: {len(faces)}"
        cv2.putText(frame, info_text, (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Save face count for this frame
        faces_detected.append(len(faces))
        
        # Write to output video if requested
        if writer:
            writer.write(frame)
        
        # Show preview if requested
        if show_preview:
            cv2.imshow('Processing Video', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\nStopped by user")
                break
        
        frame_count += 1
        
        # Progress update every 30 frames
        if frame_count % 30 == 0:
            progress = (frame_count / total_frames) * 100
            print(f"Progress: {progress:.1f}% ({frame_count}/{total_frames})")
    
    # Cleanup
    cap.release()
    if writer:
        writer.release()
    if show_preview:
        cv2.destroyAllWindows()
    
    # Print summary
    print(f"\n{'='*50}")
    print(f"Processing complete!")
    print(f"Total frames processed: {frame_count}")
    print(f"Frames with faces: {sum(1 for f in faces_detected if f > 0)}")
    print(f"Average faces per frame: {sum(faces_detected)/len(faces_detected):.2f}")
    print(f"{'='*50}\n")
    
    return True

def main():
    parser = argparse.ArgumentParser(
        description='Process video files for facial analysis'
    )
    parser.add_argument(
        '--input', '-i',
        type=str,
        required=True,
        help='Path to input video file'
    )
    parser.add_argument(
        '--output', '-o',
        type=str,
        default=None,
        help='Path to save annotated video (optional)'
    )
    parser.add_argument(
        '--no-preview',
        action='store_true',
        help='Disable video preview (faster processing)'
    )
    
    args = parser.parse_args()
    
    # Validate input file exists
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"ERROR: Video file not found: {args.input}")
        return 1
    
    # Process video
    success = process_video(
        video_path=input_path,
        output_path=args.output,
        show_preview=not args.no_preview
    )
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
