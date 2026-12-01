import cv2
import numpy as np

image = cv2.imread("flower.png")

if image is None:
    print("Error, image not found")
    exit()

cv2.imshow("Original Image", image)
cv2.imwrite("saved_image.jpg", image)

cv2.waitKey(0)
cv2.destroyAllWindows()


image = cv2.imread("dog.png")

if image is None:
    print("Error, image not found")
    exit()

cv2.imshow("Original Image", image)

cv2.imwrite("saved_image.jpg", image)

grayimage = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
cv2.imshow("Gray Scale", grayimage)



image = cv2.imread("sky.png")

if image is None:
    print("Error, image not found")
    exit()

cv2.imshow("Original Image", image)

cv2.imwrite("saved_image.jpg", image)

blue, green, red = cv2.split(image)
zeros = np.zeros_like(blue)
cv2.imshow("Blue Channel", cv2.merge([blue, zeros, zeros]))
cv2.imshow("Green Channel", cv2.merge([zeros, green, zeros]))
cv2.imshow("Red Channel", cv2.merge([zeros, zeros, red]))


cv2.waitKey(0)
cv2.destroyAllWindows()