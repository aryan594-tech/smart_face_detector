import cv2
face_cascade=cv2.CascadeClassifier("/Users/aryanrajput/Desktop/cv_install/cv_venv/learning opencv/image drawing functions/video processing/haarcascade_frontalface_alt.xml")
cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    faces=face_cascade.detectMultiScale(gray,1.1,5)
    
    
    for(x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        
    
    cv2.imshow("Webcam Face Detection",frame)
    
    if cv2.waitKey(1) & 0xff==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()