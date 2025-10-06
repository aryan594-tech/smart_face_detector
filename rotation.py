import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")

if image is None:
    print("image not found")

else:
    (h,w)=image.shape[:2]
    center=(w//2,h//2)
    M=cv2.getRotationMatrix2D(center,90,1.0)
    rotated=cv2.warpAffine(image,M,(w,h))
    cv2.imshow("original iamge",image)
    cv2.imshow("rotated iamge",rotated)
    cv2.waitKey(0)  
    cv2.destroyAllWindows()