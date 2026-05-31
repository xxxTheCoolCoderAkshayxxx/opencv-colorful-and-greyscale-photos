print("hello")
import cv2
image1=cv2.imread("beluga.jpg",cv2.IMREAD_COLOR)
#gives you the colorful image
cv2.imshow("beluga whale",image1)
#this is to show the image on the screen
cv2.waitKey(0)
#the image will be visable on the screen until the user presses any key
cv2.destroyAllWindows()
#this will close all the windows of the output
