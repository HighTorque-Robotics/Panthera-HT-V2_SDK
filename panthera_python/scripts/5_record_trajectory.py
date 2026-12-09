#!/usr/bin/env python3
"""
单主臂重力补偿程序 + 实时轨迹记录（位置+速度+夹爪）
"""
import os
import time
import numpy as np
from Panthera_lib import Panthera, TrajectoryRecorder

# ---------------- 参数区 ----------------
DO_RECORD = True                 # True=记录  False=不记录
REC_FILE = None                  # None=自动生成文件名
USE_FRICTION_COMPENSATION = False
CONTROL_DT = 0.002
RECORD_DT = 0.01
PRINT_INTERVAL = 0.1
# ---------------------------------------

def main():
    # 获取主臂当前状态
    robot_positions = robot.get_current_pos()
    robot_velocity = robot.get_current_vel()

    # 获取夹爪当前状态
    gripper_pos = robot.get_current_pos_gripper()
    gripper_vel = robot.get_current_vel_gripper()

    # 计算重力补偿力矩
    robot_gra = robot.get_Gravity(robot_positions)

    robot_tor = np.array(robot_gra)
    if USE_FRICTION_COMPENSATION:
        robot_tor += robot.get_friction_compensation(robot_velocity, Fc, Fv, vel_threshold)

    # 力矩限幅（基于电机规格）
    tau_limit = np.array([15.0, 30.0, 30.0, 15.0, 5.0, 5.0])
    robot_tor = np.clip(robot_tor, -tau_limit, tau_limit)

    # 零刚度零阻尼控制（重力补偿模式，可自由拖动）
    robot.pos_vel_tqe_kp_kd(zero_pos, zero_vel, robot_tor, zero_kp, zero_kd)

    # 夹爪零刚度零阻尼控制（可自由拖动）
    robot.gripper_control_MIT(0.0, 0.0, 0.0, robot.gripper_torque_kp, robot.gripper_torque_kd)

    # 限频打印，避免终端输出拖慢控制循环
    global last_print_time
    now = time.perf_counter()
    if now - last_print_time >= PRINT_INTERVAL:
        print("\r", end="")
        for i in range(robot.motor_count):
            print(f"J{i+1}: {robot_positions[i]:6.3f}rad {robot_velocity[i]:6.3f}rad/s | ", end="")
        if robot.has_gripper:
            print(f"夹爪: {gripper_pos:6.3f}rad {gripper_vel:6.3f}rad/s   ", end="", flush=True)
        else:
            print("夹爪: 未连接   ", end="", flush=True)
        last_print_time = now

    return (
        robot_positions,
        robot_velocity,
        gripper_pos if robot.has_gripper else None,
        gripper_vel if robot.has_gripper else None,
    )

if __name__ == "__main__":
    # 创建机器人实例
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "../robot_param/Follower.yaml")
    robot = Panthera(config_path)

    # 创建零位置和零速度数组
    zero_pos = [0.0] * robot.motor_count
    zero_vel = [0.0] * robot.motor_count
    zero_kp = robot.torque_kp
    zero_kd = robot.torque_kd
    last_print_time = 0.0

    # 摩擦补偿参数
    Fc = np.array([0.15, 0.12, 0.12, 0.12, 0.04, 0.04])
    Fv = np.array([0.05, 0.05, 0.05, 0.03, 0.02, 0.02])
    vel_threshold = 0.02

    # 实例化记录器（如开启记录）
    if DO_RECORD:
        trajectory_dir = os.path.join(script_dir, "trajectory")
        os.makedirs(trajectory_dir, exist_ok=True)
        rec_filename = REC_FILE or time.strftime("trajectory_%Y%m%d_%H%M%S.jsonl")
        rec_path = os.path.join(trajectory_dir, rec_filename)
        rec = TrajectoryRecorder(rec_path)
        print("开始记录轨迹（位置+速度+夹爪）...")
        print(f"轨迹保存路径：{rec_path}")

    try:
        # 记录轨迹之前先循环发送读取指令，避免未接收到关节状态导致关节角为999
        for i in range(10):
            robot.send_get_motor_state_cmd()
            time.sleep(0.1)
        next_time = time.perf_counter()
        next_record_time = next_time
        while True:
            state = main()                    # 重力补偿控制循环
            now = time.perf_counter()
            if DO_RECORD and now >= next_record_time:
                # 记录关节位置速度 + 夹爪位置速度
                rec.log(*state)
                next_record_time += RECORD_DT
            next_time += CONTROL_DT
            sleep_time = next_time - time.perf_counter()
            if sleep_time > 0:
                time.sleep(sleep_time)
            else:
                next_time = time.perf_counter()
    except KeyboardInterrupt:
        robot.set_brake()
        if DO_RECORD:
            rec.close()
        print("\n程序停止" + ("，轨迹已保存" if DO_RECORD else ""))
