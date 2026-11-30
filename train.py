from torch.xpu import device
from ultralytics import YOLO
if __name__ == '__main__':
    #加载模型
    model = YOLO('yolov8n.pt')
    #训练模型
    results = model.train(
        data=r"D:\挑战杯项目\Blind-Assist-Device\My_dataset\data.yaml",
        epochs=80, #训练80轮
        imgsz=640, #图片尺寸
        batch=5, #批量大小
        name='bland_assist_v3', #模型名称
        device='cpu' #设备
    )

