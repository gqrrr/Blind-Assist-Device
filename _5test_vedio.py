#导包
from ultralytics import YOLO
import cv2
#加载模型
model= YOLO(r"D:\挑战杯项目\Blind-Assist-Device\runs\detect\bland_assist_v2\weights\best.pt")
#读取视频文件
video_path=r"D:\挑战杯项目\Blind-Assist-Device\videos\888.mp4"
cap=cv2.VideoCapture(video_path)
if not cap.isOpened():
    print("无法打开视频文件")
    exit()
print("视频文件已打开")
#获取视频的帧率
fps=cap.get(cv2.CAP_PROP_FPS)
delay=int(1000/fps) if fps>0 else 30
while True:
    ret, frame = cap.read()
    if not ret:
        print("视频播放完毕")
        break
    #识别每一帧
    result=model(frame,verbose=False)
    frame=result[0].plot()
    #显示画面
    cv2.imshow('TEST',frame)
    #退出
    if cv2.waitKey(delay) & 0xFF == ord ('q'):
        break
cap.release()
cv2.destroyAllWindows()
