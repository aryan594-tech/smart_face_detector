import cv2

# Try different camera indices if 0 doesn't work
cap = cv2.VideoCapture(0)

# Check if camera opened successfully
if not cap.isOpened():
    print("Error: Could not open camera")
    print("Trying alternative camera indices...")
    
    # Try other camera indices (1, 2, etc.)
    for i in range(1, 5):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"Camera found at index {i}")
            break
    else:
        print("No camera found. Please check your camera connection.")
        exit()

# Set camera properties (optional, can help with some cameras)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

print("Camera opened successfully. Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Failed to grab frame")
        break
    
    cv2.imshow("Webcam Feed", frame)
    
    # Check for 'q' key press to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quitting...")
        break

# Clean up
cap.release()
cv2.destroyAllWindows()