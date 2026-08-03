import cv2
import numpy as np

# 图片的分辨率为200*300，这里b, g, r设为随机值，注意dtype属性
b = np.random.randint(0, 255, (200, 300), dtype=np.uint8)
g = np.random.randint(0, 255, (200, 300), dtype=np.uint8)
r = np.random.randint(0, 255, (200, 300), dtype=np.uint8)

# 合并通道，形成图片
img1 = cv2.merge([b, g, r])

# 显示图片
cv2.imshow('test1', img1)
cv2.imwrite('test1.jpg',img1)

# 自定义一张三通道图片
def creat_image():
    img2 = np.zeros([400, 400, 3], np.uint8)   # 将所有像素点的各通道数值赋0
    img2[:, :, 0] = np.ones([400, 400]) * 255   # 0通道代表B
    img2[:, :, 1] = np.ones([400, 400]) * 255   # 1通道代表G
    #img2[:, :, 2] = np.ones([400, 400]) * 255   # 2通道代表R
    cv2.imshow("test2",img2)
    cv2.imwrite('test2.jpg',img2)

creat_image()
cv2.waitKey(0)
cv2.destroyAllWindows()
