from pathlib import Path
from tsdet.dataset import ensure_dataset_yaml
from tsdet.paths import DEFAULT_DATA_YAML
from tsdet.weights import resolve_weights_arg
from ultralytics import YOLO

def main():
    # 需要验证训练权重
    weights = resolve_weights_arg(r'runs/detect/traffic_sign/weights/best.pt')

    split = "val"

    imgsz = 640

    device = '0'

    batch = 16

    data_yaml = ensure_dataset_yaml(Path(DEFAULT_DATA_YAML).resolve())

    model = YOLO(str(weights))

    model.val(
        data=str(data_yaml),
        split=split,
        imgsz=imgsz,
        batch=batch,
        device=device
    )


if __name__ == '__main__':
    main()