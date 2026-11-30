#导包
import json
import os
import glob
#路径
path=r"D:\挑战杯项目\Blind-Assist-Device\picture"
classes=["step","floor","door curtain","wall","door","glass door","glass wall","tree","obstacle","grass","railing","corridor"]
#遍历json文件
json_files=glob.glob(os.path.join(path,"*.json"))
if len(json_files) == 0:
    print("没有找到json文件")
print(f"找到{len(json_files)}个json文件")
for json_file in json_files:
    #读取json文件
    with open(json_file,'r',encoding='utf-8') as f:
        data=json.load(f)
    #获取图片宽高
    w=data["imageWidth"]
    h=data["imageHeight"]
    #对应TXT文件路径
    txt_file=json_file.replace("json","txt")
    with open(txt_file,'w') as f:
        for shape in data["shapes"]:
            label=shape["label"]
            if label not in classes:
                continue
            class_id=classes.index(label)
            #获取坐标
            points=shape["points"]
            x1=points[0][0]
            y1=points[0][1]
            x2=points[1][0]
            y2=points[1][1]
            x=(x1+x2)/2/w
            y=(y1+y2)/2/h
            W=(x2-x1)/w
            H=(y2-y1)/h
            #写入TXT文件
            f.write(f"{class_id} {x:.6f} {y:.6f} {W:.6f} {H:.6f}\n")
print("json文件转txt文件完成")
