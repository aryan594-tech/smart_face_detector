import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")
if image is not None:
    success=cv2.imwrite("output_pyhton.png",image)
    if success:
        print("image is successively saved as 'output_pyhton.png'")
    else:
        print("failed to save the image")
else:
    print("couldn't laod the image")
    