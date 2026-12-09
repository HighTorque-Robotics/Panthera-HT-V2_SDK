"""
Panthera-HT SDK V2.0 机械臂控制库

提供高层次的机械臂控制接口，包括运动学、动力学、轨迹规划和主从遥操作功能。

使用示例:
    from Panthera_lib import Panthera, TrajectoryRecorder

    # 创建机器人实例
    robot = Panthera()

    # 获取当前关节角度
    joint_pos = robot.get_current_pos()

    # 单关节位置速度控制（每个关节独立设置）
    robot.Joint_Pos_Vel([0, 0.5, -0.5, 0, 0.5, 0],
                        [0.5]*6, acc=None)  # 使用 YAML acceleration

    # 关节空间运动（duration 用于计算速度，不保证严格同步到达）
    robot.moveJ([0, 0.5, -0.5, 0, 0.5, 0],
                              duration=2.0)
"""

__version__ = "2.0.0"
__author__ = "HighTorque Robotics"

# 导入主要类
from .Panthera import Panthera
from .recorder import Recorder as TrajectoryRecorder

# 导出公共API
__all__ = [
    'Panthera',
    'TrajectoryRecorder',
]
