import cv2
import numpy as np
image=cv2.imread("/Users/aryanrajput/Documents/clear image.jpeg")
kernel=np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
sharpened=cv2.filter2D(image,-1,kernel)
cv2.imshow("original iamge",image)
cv2.imshow("sharpened iamge",sharpened)
cv2.waitKey(0)
cv2.destroyAllWindows()