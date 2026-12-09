#!/usr/bin/env python3
import time
import math
import os
import sys
from sdk_config import create_robot, load_motor_gains


if __name__ == "__main__":
    # 创建机器人实例
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "../../robot_param", "Follower.yaml")
    kp, kd = load_motor_gains(config_path)
    robot = create_robot(config_path)

    try:
        motors = robot.motors

        cnt = 0

        print(f"控制 {len(motors)} 个电机") 

        while True:
            # 打印所有电机状态
            if(cnt% 100 == 0):
                for motor in motors:
                    state = motor.get_motor_state()
                    print(f"电机 {motor.get_id()} 状态:")
                    print(f"  位置: {state.position:.4f} rad ({math.degrees(state.position):.2f} deg)")
                    print(f"  速度: {state.velocity:.4f} rad/s")
                    print(f"  力矩: {state.torque:.4f} Nm")
                    print(f"  模式: {state.mode}")
                    print(f"  故障码: 0x{state.fault:02X}")
                print("-" * 40)
            cnt += 1

            for index, motor in enumerate(motors):
                # 设置目标位置为正弦波变化
                t = time.time()
                pos = 1.0 * math.pi * math.sin(2.0 * math.pi * 0.1 * t)  # 0.1 Hz, 幅值1.0 rad
                vel = 0.2 * math.pi * math.pi * math.cos(2.0 * math.pi * 0.1 * t)  # 目标速度为位置导数
                motor.pos_vel_tqe_kp_kd(pos, vel, 0.0, kp[index], kd[index])
            robot.send()
            
            time.sleep(0.001)
    finally:
        robot.stop()
        robot.send()
