#!/usr/bin/env python3
import time
import math
import os
import sys
from sdk_config import create_robot


if __name__ == "__main__":
    # 创建机器人实例
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "../../robot_param", "Follower.yaml")
    robot = create_robot(config_path)

    try:
        motors = robot.motors

        cnt = 0

        print(f"控制 {len(motors)} 个电机") 
        
        while True:
            # 打印所有电机状态
            if(cnt% 5 == 0):
                for motor in motors:
                    state = motor.get_motor_state()
                    print(f"电机 {motor.get_id()} 状态:")
                    print(f"  位置: {state.position:.4f} rad ({math.degrees(state.position):.2f} deg)")
                    print(f"  速度: {state.velocity:.4f} rad/s")
                    print(f"  力矩: {state.torque:.4f} Nm")
                    print(f"  模式: {state.mode}")
                    print(f"  故障码: 0x{state.fault:02X}")
                print("-" * 40)

            robot.request_motor_state()
            robot.send()
            
            cnt += 1
            if(cnt >= 50):
                cnt = 0
                break
            time.sleep(0.1)

        robot.motor_zero_pos_reset()
        time.sleep(1.0)
        robot.reset()
        robot.send()
        time.sleep(1.0)

        while True:
            # 打印所有电机状态
            if(cnt% 5 == 0):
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
            robot.request_motor_state()
            robot.send()
            time.sleep(0.1)
    finally:
        robot.stop()
        robot.send()
