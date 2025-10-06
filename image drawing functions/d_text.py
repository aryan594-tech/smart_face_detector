import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")

if image is None:
    print("image not found")
else:
    print("image loaded successfully")
    org=(10,50)
    text="hello world"
    color=(255,0,0)
    thickness=7
    fontScale=1
    cv2.putText(image,text,org,cv2.FONT_HERSHEY_SIMPLEX,fontScale,thickness)
    cv2.imshow("adding text over image",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
