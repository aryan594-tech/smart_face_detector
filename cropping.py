import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")

if image is not None:
    cropped=image[100:400,200:500]
    cv2.imshow("original iamge",image)
    cv2.imshow("cropped iamge",cropped)
    cv2.waitKey(0)  
    cv2.destroyAllWindows()

