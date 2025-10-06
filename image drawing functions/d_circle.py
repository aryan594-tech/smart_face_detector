import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")

if image is None:
    print("image not found")
else:
    print("image loaded successfully")
    center=(50,50)
    radius=50
    color=(0,0,255)
    thickness=4
    cv2.circle(image,center,radius,color,thickness)
    cv2.imshow("image focing circle",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
