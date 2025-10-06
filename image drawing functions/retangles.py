import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")

if image is None:
    print("image not found")
else:
    print("image loaded successfully")
    pt1,pt2=(50,50),(200,200)
    color=(0,0,255)
    thickness=4
    cv2.rectangle(image,pt1,pt2,color,thickness)
    cv2.imshow("image focing rectangle",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
