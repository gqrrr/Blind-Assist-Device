#导包
import cv2
import os
#路径
vedio_dir=r"D:\挑战杯项目\Blind-Assist-Device\videos"
output_dir=r"D:\挑战杯项目\Blind-Assist-Device\picture"
#创建文件夹(如果不存在，就创建)
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
#遍历查找视频--列表推导式
vedio_file=[f for f in os.listdir(vedio_dir) if f.endswith('.mp4')]
print(f"找到{len(vedio_file)}个视频文件")
#建立抽帧标准
frame_interval=15 #每15帧抽一帧
#遍历文件进行抽帧
for Vedio in vedio_file:
    #视频路径
    vedio_path=os.path.join(vedio_dir,Vedio)
    cap=cv2.VideoCapture(vedio_path)
    if not cap.isOpened():
        print("无法打开视频文件")
        continue
    count=0
    #防止名字冲突
    picture_name=Vedio.split('.')[0]
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        #每15帧抽一帧
        if count % frame_interval == 0:
            #保存图片
            picture_path=os.path.join(output_dir,f"{picture_name}_{count}.jpg")
            success,img_bytes=cv2.imencode('.jpg',frame)
            if success:
                img_bytes.tofile(picture_path)
            else:
                print("保存图片失败")
        count+=1
    cap.release()
    print(f"{Vedio}的抽帧完成")
print("所有视频的抽帧完成")
