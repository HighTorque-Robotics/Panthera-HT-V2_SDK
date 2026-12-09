"""复用 Follower/Leader 配置中的 robot.param_file 初始化底层 SDK。"""

from pathlib import Path
from tempfile import TemporaryDirectory

import yaml


def create_robot(config_path):
    """转换入口格式；电机参数仍来自原 YAML，不复制维护另一份配置。"""
    import hightorque_robot as htr

    config_path = Path(config_path).resolve()
    with config_path.open(encoding="utf-8") as stream:
        config = yaml.safe_load(stream)
    param_path = Path(config["robot"]["param_file"])
    if not param_path.is_absolute():
        param_path = config_path.parent / param_path
    param_path = param_path.resolve(strict=True)

    # SDK 在构造时同步读取配置；构造完成（或失败）后删除临时入口。
    with TemporaryDirectory(prefix="panthera-motor-") as directory:
        sdk_path = Path(directory) / "robot.yaml"
        sdk_path.write_text(
            yaml.safe_dump({"param_file": str(param_path)}), encoding="utf-8"
        )
        robot = htr.Robot(str(sdk_path))
        return robot


def load_motor_gains(config_path):
    """按关节顺序读取增益；电机表额外的最后一个电机使用夹爪增益。"""
    import math

    config_path = Path(config_path).resolve()
    with config_path.open(encoding="utf-8") as stream:
        config = yaml.safe_load(stream)
    control = config["control"]
    param_path = config_path.parent / config["robot"]["param_file"]
    with param_path.open(encoding="utf-8") as stream:
        motors = yaml.safe_load(stream)["robot"]["canport"]
    motor_count = sum(len(port["motor"]) for port in motors.values())
    kp, kd = list(control["kp"]), list(control["kd"])
    if len(kp) != len(kd) or motor_count not in (len(kp), len(kp) + 1):
        raise ValueError("YAML kp/kd 数量与关节及夹爪电机数量不一致")
    if motor_count == len(kp) + 1:
        kp.append(control["gripper_kp"])
        kd.append(control["gripper_kd"])
    if any(not math.isfinite(v) or v < 0 for v in kp + kd):
        raise ValueError("YAML kp/kd 必须为非负有限数值")
    return kp, kd

