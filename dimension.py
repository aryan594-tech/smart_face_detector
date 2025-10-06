import cv2
image=cv2.imread("/Users/aryanrajput/Documents/download (1).jpeg")
if image is not None:
    h,w,c=image.shape
    print(f"Image Loaded\n,Height: {h}\n,Width:  {w} \n,Channel: {c}")
else:
    print("coul not found the image")