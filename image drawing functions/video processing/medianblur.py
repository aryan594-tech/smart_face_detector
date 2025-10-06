import cv2
image=cv2.imread("/Users/aryanrajput/Documents/coarse image.jpeg")

blurred=cv2.medianBlur(image,11)
cv2.imshow("original iamge",image)
cv2.imshow("blurred iamge",blurred)
cv2.waitKey(0)
cv2.destroyAllWindows() 