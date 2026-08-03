import numpy as np
import cv2

# 创建一个黑色的背景图
# 大小为500x500 的图片，有3个channels,分别对应蓝色，绿色，红色
# 因为我们使用了np.zeros, 会对这三个channels 分别赋予0，（0,0,0）也就是黑色
# np.uint8 代表我们数组的类型
img = np.zeros((500, 500, 3), np.uint8)

# 画一条对角蓝线，厚度为5 px
# 参数分别是起始点，重点，颜色：蓝色，厚度：5 px
cv2.line(img, (0, 0), (500, 500), (255, 0, 0), 5)
# 画一个绿色的在窗口右上角的矩形
cv2.rectangle(img, (384, 0), (510, 128), (0, 255, 0), 3) # 参数为：左上角，右下角，绿色，粗细
# 画一个圆
cv2.circle(img, (447, 63), 63, (0, 0, 255), -1) # 圆的中心坐标，半径，红色，厚度为-1表明颜色填满整个圆


img2 = cv2.imread("dog.jpg")
font = cv2.FONT_HERSHEY_SIMPLEX  # 字体类型
# 参数是OpenCV 输入文本数据，放置文本的位置坐标，字体类型，字体大小，颜色为白色，厚度为2
cv2.putText(img2, 'xyz', (10, 50), font, 2, (255, 0, 0), 2)

cv2.imwrite("dog_font.jpg", img2)

print(img2)

# 展示图像
cv2.imshow('img', img)
cv2.imshow('img2', img2)
k = cv2.waitKey(0)
cv2.destroyAllWindows()
