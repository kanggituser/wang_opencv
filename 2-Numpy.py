import cv2  # 导入cv2 
import numpy as np

# 导入灰度模式的彩色图片一张
img = cv2.imread('gif.jpg', 0) # py文件夹同目录下的图片；0代表灰度模式
img2 = cv2.imread('gif.jpg') 
#打印一块矩阵说明图片放好了
#print(img)
print(img[100,10]) #某个点的像素值
print(img2[100,10,0])  #蓝色值
print(img2[100,10,1])  #绿色值
print(img2[100,10,2])  #红色值

for i in range (100):
        img2[i,i] = [0,0,0] # 这个范围改黑色


# 可以拖拽边框，进行缩放
cv2.namedWindow('gif', cv2.WINDOW_NORMAL)

cv2.imshow('gif',img2)  # 第一个参数是窗口名称，第二个参数是图像
cv2.waitKey(0)  # 键盘绑定函数，等待按键
cv2.destroyAllWindows() # 按下键盘中的按键，启动该程序销毁所有窗口

cv2.imwrite('b_w_gif.jpg', img2)  # 保存的文件名字，要保存的图像目表

# 访问图片属性
print(img.shape)
# (357,362,3) # 图像的行数、列数、（通道数：（彩图=3）（灰图没有））

# 像素的总数(行数x列数x通道数)可以用img.size来得到：
print(img.size) 
# 129234

# 图片数据类型
print(img.dtype)
# uint8

