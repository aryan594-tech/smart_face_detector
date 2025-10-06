import cv2
image=cv2.imread("/Users/aryanrajput/Documents/clear image.jpeg")

blurred=cv2.GaussianBlur(image,(5,5),0)
cv2.imshow("original iamge",image)
cv2.imshow("blurred iamge",blurred)
cv2.waitKey(0)
cv2.destroyAllWindows() 