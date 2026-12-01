
from pathlib import Path
from tsdet.paths import RUN_DIRS, ROOT


def find_best_weights(runs_subdir='detect'):
    base = ROOT / 'runs' / runs_subdir
    name = RUN_DIRS

    direct = base / name / "traffic_sign" / "weights" / "best.nt"


    return direct

def resolve_weights_arg(weights):

    if weights and str(weights).strip():
        p = Path(weights).expanduser().resolve()
        print("p",p)
        if not p.is_file():
            raise FileNotFoundError("权重文件不存在")
        return p

    found = find_best_weights()
    print(found)
    if found is None:
        raise FileNotFoundError("权重文件不存在")
    print(f"权重文件使用的是{found}")
    return found


# find_best_weights("detect")

