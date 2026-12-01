# 项目根目录和默认配置文件

from pathlib import Path

# E:\code\llxysx\交通标识检测\dataset.yaml
# ROOT为项目的根目录
ROOT = Path(__file__).resolve().parent.parent
# 训练的配置文件
DEFAULT_DATA_YAML = ROOT / 'dataset.yaml'
# 训练结果的路径
RUN_DIRS = ROOT / 'runs' / 'detect'
# print(RUN_DIRS)