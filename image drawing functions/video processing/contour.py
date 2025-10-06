
import cv2
image=cv2.imread("/Users/aryanrajput/Documents/triangle.png")
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
_, thresh=cv2.threshold(gray,200,255,cv2.THRESH_BINARY)

#find contours
contours,heirarchy=cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(image, contours,-1,(255,0,0),3)
for contour in contours:
    approx=cv2.approxPolyDP(contour,0.01*cv2.arcLength(contour,True),True)
    
    corners=len(approx)
    
    if corners ==3:
        shape_name="Triangle"
    elif corners ==4:
        shape_name="Rectangle"
    elif corners ==5:
        shape_name="Pentagon"
    elif corners >5:
        shape_name="Circle"
    
    else:
        shape_name="unknown"
    
    
    cv2.drawContours(image,[approx],0,(255,0,0),2)
    x=approx.ravel()[0]    
    y=approx.ravel()[1]    
    cv2.putText(image,shape_name,(x,y),cv2.FONT_ITALIC,0.6,True)
cv2.imshow("contours",image)
cv2.waitKey(0)
cv2.destroyAllWindows