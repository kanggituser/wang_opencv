import cv2
import os

# 1. 获取需要批量添加水印的文件夹的名字
folder_name = input("请输入要批量添加水印的文件夹的名字：")

# 2. 获取文件中所有文件的名字
file_names = os.listdir(folder_name)

# 3. 使用cv2进行处理
for name in file_names:
    # 拼接完整路径
    full_path = os.path.join(folder_name, name)
    img = cv2.imread(full_path)
    # 跳过无法读取的文件（不是图片）
    if img is None:
        continue
        
    font = cv2.FONT_HERSHEY_SIMPLEX
    # putText补齐参数：文字、坐标、字体、大小、颜色、线条粗细
    cv2.putText(img,'66778899',(10,50),font,1,(255,0,0),2)
    
    save_path = os.path.join(folder_name, "new_" + name)
    cv2.imwrite(save_path, img)

print("全部处理完成！")