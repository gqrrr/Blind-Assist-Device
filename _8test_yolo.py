#导包
from ultralytics import YOLO
import cv2
import serial
import time

#串口配置
SERIAL_PORT = 'COM5'
SERIAL_BAUDRATE = 115200
#异常处理
try:
    #创建串口对象
    ser=serial.Serial(SERIAL_PORT,SERIAL_BAUDRATE,timeout=0.1)
    print(f"成功打开串口{SERIAL_PORT}")
except Exception as e:
    print(f"无法打开串口{SERIAL_PORT}: {e}")
    ser=None

#创建模型
model= YOLO(r"D:\挑战杯项目\Blind-Assist-Device\runs\detect\bland_assist_v3\weights\best.pt"
            )
model_general=YOLO('yolov8n.pt')

#调用摄像头
cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("无法打开摄像头")
    exit()
print("摄像头已打开")

#主循环
while True:
    ret, frame = cap.read()
    if not ret:
        print("无法获取画面")
        break
    #获取画面的高度和宽度--算面积
    h,w=frame.shape[:2]
    frame_area=h*w
    #记录要发给STM32的内容
    Send_message='0'
    #图像显示
    display_text='SAFE'
    box_color=(0,255,0) #绿色

    #官方模型
    #识别画面
    result_general=model_general(frame,verbose=False)
    for box in result_general[0].boxes:
        #获取物品的名字
        name=model_general.names[int(box.cls[0])]
        #获取物品框的坐标
        x1,y1,x2,y2=box.xyxy[0].cpu().numpy()
        #获取物品框的面积
        box_area=(x2-x1)*(y2-y1)
        #算物品所占比例
        ratio=box_area/frame_area
        #判断是否危险(物品所占比例在15%以上)->调至20%->25%
        if ratio>0.25:
            if name=='person':
                Send_message='1'
                display_text='DANGER:person!'
                box_color=(0,0,255) #红色
                break
            elif name=='car':
                Send_message='2'
                display_text='DANGER:car!'
                box_color=(0,0,255) #红色
                break
            elif name=='chair':
                Send_message='3'
                display_text='DANGER:chair!'
                box_color=(0,0,255) #红色
                break
            elif name=='motorbike':
                Send_message='4'
                display_text='DANGER:motorbike!'
                box_color=(0,0,255) #红色
                break
            elif name=='bicycle':
                Send_message='5'
                display_text='DANGER:bicycle!'
                box_color=(0,0,255) #红色
                break
    result=model(frame,verbose=False)
    for box in result[0].boxes:
        #获取物品的名字
        name=model.names[int(box.cls[0])]
        #获取物品框的坐标
        x1,y1,x2,y2=box.xyxy[0].cpu().numpy()
        #获取物品框的面积
        box_area=(x2-x1)*(y2-y1)
        #算物品所占比例
        ratio=box_area/frame_area
        #判断是否危险(物品所占比例在15%以上)->调至20%->25%
        if ratio>0.25:
            if name == 'step':
                Send_message = '6'
                display_text = 'DANGER:step!'
                box_color = (0, 0, 255)  # 红色
                break
            if name == 'obstacle':
                Send_message = '7'
                display_text = 'DANGER:obstacle!'
                box_color = (0, 0, 255)  # 红色
                break
            if name == 'door':
                Send_message = '8'
                display_text = 'DANGER:door!'
                box_color = (0, 0, 255)  # 红色
                break

    #绘制框架
    boder=result_general[0].plot()
    boder=result[0].plot(img=boder)
    #根据是否安全输出提示--发送串口数据
    if ser:
        ser.write(Send_message.encode())
    if Send_message!='0':
        cv2.putText(boder,f"{display_text}",(20,50),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,0,255),2)
    else:
        cv2.putText(boder,f"{display_text}",(20,50),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)
    #显示画面
    cv2.imshow('TEST_YOLO',boder)
    #按q键退出
    if cv2.waitKey(1)&0xFF==ord('q'):
        break

#释放资源
if ser:
    ser.write('0'.encode())
    time.sleep(0.1)
    ser.close()
cap.release()
cv2.destroyAllWindows()
