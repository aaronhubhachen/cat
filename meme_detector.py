import cv2
import mediapipe as mp
import numpy as np
import os

class MemeDetector:
    def __init__(self):
        # Initialize MediaPipe face detection and face mesh
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mp_drawing = mp.solutions.drawing_utils
        
        # Initialize face detection and face mesh
        self.face_detection = self.mp_face_detection.FaceDetection(min_detection_confidence=0.5)
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Load meme images
        self.blank_img = cv2.imread('blank.jpg')
        self.mouth_img = cv2.imread('mouth.jpg')
        
        # Check if images loaded successfully
        if self.blank_img is None:
            print("Warning: blank.jpg not found or couldn't be loaded")
        if self.mouth_img is None:
            print("Warning: mouth.jpg not found or couldn't be loaded")
        
        # State tracking for smoother transitions
        self.mouth_open_history = []
        self.history_size = 5  # Number of frames to consider for smoothing
    
    def calculate_mouth_openness(self, landmarks):
        """Simple mouth openness detection"""
        # Just use the center points of upper and lower lips
        upper_lip = landmarks[13]  # Upper lip center
        lower_lip = landmarks[18]    # Lower lip center
        
        # Simple vertical distance between lips
        distance = abs(upper_lip[1] - lower_lip[1])
        return distance
    
    def detect_mouth_state(self, frame):
        """Detect if mouth is open or closed - simplified and conservative"""
        # Convert BGR to RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame
        results = self.face_mesh.process(rgb_frame)
        
        # Default to closed mouth (show blank.jpg)
        mouth_is_open = False
        
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # Convert landmarks to pixel coordinates
                h, w, _ = frame.shape
                landmarks = []
                for landmark in face_landmarks.landmark:
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    landmarks.append([x, y])
                
                # Calculate mouth openness
                mouth_opening = self.calculate_mouth_openness(landmarks)
                
                # Threshold: if lips are more than 100 pixels apart, mouth is open
                mouth_open_threshold = 100.0
                
                # Only consider mouth open if it's clearly above threshold
                mouth_is_open = mouth_opening > mouth_open_threshold
                
                break
        
        return mouth_is_open
    
    def get_meme_image(self, mouth_is_open):
        """Return the appropriate meme image based on mouth state"""
        if mouth_is_open:
            return self.mouth_img
        else:
            return self.blank_img
    
    def run(self):
        """Main application loop"""
        # Initialize camera
        cap = cv2.VideoCapture(0)
        
        # Create meme display window
        cv2.namedWindow('Meme Display', cv2.WINDOW_NORMAL)
        cv2.resizeWindow('Meme Display', 400, 400)
        
        # Create camera display window
        cv2.namedWindow('Camera Feed', cv2.WINDOW_NORMAL)
        
        print("Starting meme detector...")
        print("Press 'q' to quit")
        
        while True:
            # Read frame from camera
            ret, frame = cap.read()
            if not ret:
                print("Failed to read from camera")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Detect mouth state
            mouth_is_open = self.detect_mouth_state(frame)
            
            # Get appropriate meme image
            meme_img = self.get_meme_image(mouth_is_open)
            
            # Display camera feed
            cv2.imshow('Camera Feed', frame)
            
            # Display meme image
            if meme_img is not None:
                # Resize meme image to fit display window
                meme_resized = cv2.resize(meme_img, (400, 400))
                cv2.imshow('Meme Display', meme_resized)
            
            # Add status text to camera feed
            status_text = "Mouth: OPEN" if mouth_is_open else "Mouth: CLOSED"
            meme_text = "Showing: MOUTH meme" if mouth_is_open else "Showing: BLANK meme"
            
            # Color coding for status
            color = (0, 255, 0) if mouth_is_open else (0, 0, 255)
            
            cv2.putText(frame, status_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
            cv2.putText(frame, meme_text, (10, 70), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()

def main():
    """Main function to run the meme detector"""
    detector = MemeDetector()
    detector.run()

if __name__ == "__main__":
    main()
