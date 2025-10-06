import cv2
import os
import sys


def load_cascade(filename):
    path = os.path.join(SCRIPT_DIR, filename)
    cascade = cv2.CascadeClassifier(path)
    if cascade.empty():
        print(f"Warning: Cascade file not found or failed to load: {path}")
    return cascade


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Load cascades (files should be placed next to this script). Missing cascades are allowed.
face_cascade = load_cascade('haarcascade_frontalface_alt.xml')
eye_cascade = load_cascade('haarcascade_eye (1).xml')
smile_cascade = load_cascade('haarcascade_smile.xml')
upperbody_cascade = load_cascade('haarcascade_upperbody.xml')
lowerbody_cascade = load_cascade('haarcascade_lowerbody.xml')


def any_cascade_loaded(*cascades):
    return any(c is not None and not c.empty() for c in cascades)


def main(camera_index=0):
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        print(f"Error: Unable to open camera index {camera_index}")
        sys.exit(1)

    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            print("Warning: couldn't read frame from camera, exiting")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Face detection (if available)
        faces = []
        if face_cascade is not None and not face_cascade.empty():
            faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            roi_gray = gray[y:y + h, x:x + w]
            roi_color = frame[y:y + h, x:x + w]

            # Eyes detection inside face ROI (use gray ROI)
            if eye_cascade is not None and not eye_cascade.empty():
                eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=5, minSize=(15, 15))
                for (ex, ey, ew, eh) in eyes:
                    cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 1)
                if len(eyes) > 0:
                    cv2.putText(frame, "Eyes Detected", (x, y - 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

            # Smile detection inside face ROI (use gray ROI)
            if smile_cascade is not None and not smile_cascade.empty():
                smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.7, minNeighbors=20)
                for (sx, sy, sw, sh) in smiles:
                    cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (0, 0, 255), 1)
                if len(smiles) > 0:
                    cv2.putText(frame, "Smiling", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

        # Upperbody detection on full frame
        if upperbody_cascade is not None and not upperbody_cascade.empty():
            uppers = upperbody_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)
            for (ux, uy, uw, uh) in uppers:
                cv2.rectangle(frame, (ux, uy), (ux + uw, uy + uh), (0, 165, 255), 2)
                cv2.putText(frame, "Upper Body", (ux, uy - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 165, 255), 2)

        # Lowerbody detection on full frame
        if lowerbody_cascade is not None and not lowerbody_cascade.empty():
            lowers = lowerbody_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3)
            for (lx, ly, lw, lh) in lowers:
                cv2.rectangle(frame, (lx, ly), (lx + lw, ly + lh), (255, 165, 0), 2)
                cv2.putText(frame, "Lower Body", (lx, ly - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 165, 0), 2)

        cv2.imshow("Smart Face Detector", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    # Optionally accept camera index from command line
    cam_idx = 0
    if len(sys.argv) > 1:
        try:
            cam_idx = int(sys.argv[1])
        except ValueError:
            print("usage: python face_eye_smile.py [camera_index]")
            sys.exit(1)
    main(cam_idx)
