#!/usr/bin/env python3
"""
回放 *.jsonl 轨迹文件（单臂+夹爪）
支持位置+速度+夹爪回放
"""
import os,sys
import numpy as np
from Panthera_lib import Panthera, TrajectoryRecorder

# ---------------- 参数区 ----------------
TRAJECTORY_FILE = "trajectory_test1.jsonl"  # scripts/trajectory 文件夹中的轨迹文件名

# 关节PD增益

# 夹爪PD增益

# 摩擦补偿参数
Fc = [0.15, 0.12, 0.12, 0.12, 0.04, 0.04]
Fv = [0.05, 0.05, 0.05, 0.03, 0.02, 0.02]
vel_threshold = 0.02

# 力矩限制
tau_limit = [15.0, 30.0, 30.0, 15.0, 5.0, 5.0]
# ---------------------------------------

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    trajectory_path = os.path.join(script_dir, "trajectory", TRAJECTORY_FILE)
    if not os.path.isfile(trajectory_path):
        print(f"文件不存在：{trajectory_path}")
        sys.exit(1)

    # 创建机器人（用与记录时相同的 config）
    config_path = os.path.join(script_dir, "../robot_param/Follower.yaml")
    robot = Panthera(config_path)

    print(f"开始回放: {trajectory_path}")
    print("数据格式: 自动检测（支持位置+速度+夹爪）")

    try:
        # 一键回放（按记录时真实时间间隔发位置+速度+夹爪）
        TrajectoryRecorder.play(
            robot=robot,
            filepath=trajectory_path,
            kp=robot.kp,
            kd=robot.kd,
            fc=Fc,
            fv=Fv,
            vel_threshold=vel_threshold,
            tau_limit=tau_limit,
            gripper_kp=robot.gripper_kp,
            gripper_kd=robot.gripper_kd
        )

    except KeyboardInterrupt:
        robot.set_brake()
        print("\n\n程序被中断")
    except Exception as e:
        robot.set_brake()
        print(f"\n错误: {e}")
    finally:
        robot.set_brake()
        print("\n\n所有电机已停止")
