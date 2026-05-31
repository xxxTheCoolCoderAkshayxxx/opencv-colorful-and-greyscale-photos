import cv2
image1=cv2.imread("panda.jpg",cv2.IMREAD_COLOR)
#gives you the colorful image
cv2.imshow("panda",image1)
#this is to show the image on the screen
cv2.waitKey(0)
image2=cv2.imread("panda.jpg",cv2.IMREAD_GRAYSCALE)
cv2.imshow("panda in grey scale",image2)
cv2.waitKey(0)
#the image will be visable on the screen until the user presses any key
cv2.destroyAllWindows()
#this will close all the windows of the output