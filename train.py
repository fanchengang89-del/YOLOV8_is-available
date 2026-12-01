from tsdet.paths import DEFAULT_DATA_YAML, ROOT, RUN_DIRS
from ultralytics import YOLO

def main():
    # 要训练的数据集文件路径
    data = DEFAULT_DATA_YAML
    # 预训练的权重
    model = 'yolov8n.pt'
    # 训练轮次
    epochs = 3

    imgsz = 640

    batch = 16

    device = ''

    project = RUN_DIRS

    name = 'traffic_sign'

    workers = 0

    model = YOLO(model)

    model.train(
        data=data,
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        device=device,
        project=project,
        name=name,
        workers=workers,
        exist_ok=True
    )
    out = ROOT / project /name / 'weights'

    print(f"当前训练任务完成，权重存放在{out}中")

if __name__ == '__main__':
    main()