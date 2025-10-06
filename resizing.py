import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")

if image is not None:
    print("image not fount")

else:
    print("image laoded")
    
    resized=cv2.resize(image,(300,300))
    
    cv2.imshow("original iamge",image)
    cv2.imshow("resized iamge",resized)
    
    cv2.imwrite("resized_output.png",resized)
    cv2.waitKey(0)  
    cv2.destroyAllWindows()