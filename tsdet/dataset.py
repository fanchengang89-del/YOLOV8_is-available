import sys
# 进行数据集的目录检测与获取

from pathlib import Path
import os

def parse_dataset_root(data_yaml: Path) -> Path:
    rel = ""
    with open(data_yaml, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("path:"):
                rel = s.split(':', 1)[1].strip().strip('"').strip("'")
                break
    if not rel:
        raise ValueError("当前dataset.yaml中的路径不存在")
    return (data_yaml.parent / rel).resolve()

# res = parse_dataset_root(Path("../dataset.yaml"))
# 确保数据集的目录存在
def ensure_dataset_yaml(data_yaml: Path) -> Path:
    data_yaml = data_yaml.resolve()
    if not data_yaml.exists():
        raise FileNotFoundError(f"数据集文件不存在: {data_yaml}")
    return data_yaml

# print(ensure_dataset_yaml(res))

# 读取数据集里面的内容
def check_train_val_layout(data_yaml: Path) -> Path:
    data_yaml = ensure_dataset_yaml(data_yaml)
    try:
        ds_root = parse_dataset_root(data_yaml)
    except ValueError as e:
        print(f'[错误]{e}')
        sys.exit(1)

    train_img = ds_root / "train" / "images"
    val_img = ds_root / "valid" / "images"
    if not train_img.is_dir() or not val_img.is_dir():
        print(f"[错误]数据集目录结构有误: {ds_root}")
        sys.exit(1)

    n_train = len([p for p in train_img.iterdir() if p.is_file()])
    n_val = len([p for p in val_img.iterdir() if p.is_file()])
    print(f"[就绪] 训练图片：{n_train}张， 验证集：{n_val}张")
    print(f"[就绪] 数据集根目录：{ds_root}")
    return data_yaml


