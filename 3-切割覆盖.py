import cv2

img1 = cv2.imread("dog.jpg")
img2 = cv2.imread("gif.jpg")

# 在行50-250 像素，列50-250 像素的位置放上另外一个图片
# 第1个0:200 表示 在行0-200
# 第2个0:200 表示 在列0-200
img1[50:200, 50:200] = img2[0:150, 0:150] 

cv2.imwrite("dog_change.jpg", img1)

# 可以拖拽边框，进行缩放
cv2.namedWindow('dog_change', cv2.WINDOW_NORMAL)

cv2.imshow('dog_change',img1)  # 第一个参数是窗口名称，第二个参数是图像
cv2.waitKey(0)  # 键盘绑定函数，等待按键
cv2.destroyAllWindows() # 按下键盘中的按键，启动该程序销毁所有窗口

