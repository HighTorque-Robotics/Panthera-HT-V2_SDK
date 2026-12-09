#!/usr/bin/env python3
"""
获取并打印机械臂关节状态和温度信息
实时显示6个关节和夹爪的当前状态
"""
import time
from Panthera_lib import Panthera
from hightorque_robot import QueryMode

def print_robot_state(robot):
    """打印机器人状态信息"""
    # 获取关节角度
    robot.send_get_motor_state_cmd()
    positions = robot.get_current_pos()
    velocities = robot.get_current_vel()
    torque = robot.get_current_torque()
    states = robot.get_current_state()

    # 获取夹爪状态
    gripper_state = robot.get_current_state_gripper()
    
    print("\n" + "="*50)
    print("机械臂状态信息")
    print("="*50)
    
    # 打印6个关节信息
    for i in range(robot.motor_count):
        print(f"关节{i+1}: 位置={positions[i]:7.3f} rad, 速度={velocities[i]:7.3f} rad/s, 力矩={torque[i]:7.3f}, 温度={states[i].temp_mos:5.1f} °C, 模式={states[i].mode}, 故障码=0x{states[i].fault:02X}")
        # print(f"关节{i+1}: 位置={positions[i]:7.3f} rad, 速度={velocities[i]:7.3f} rad/s, 力矩={torque[i]:7.3f}, 模式={states[i].mode}, 故障码=0x{states[i].fault:02X}")
    # 打印夹爪信息
    if robot.has_gripper:
        print(f"夹爪:   位置={gripper_state.position:7.3f} rad, 速度={gripper_state.velocity:7.3f} rad/s, 温度={gripper_state.temp_mos:5.1f} °C, 模式={gripper_state.mode}, 故障码=0x{gripper_state.fault:02X}")
        # print(f"夹爪:   位置={gripper_state.position:7.3f} rad, 速度={gripper_state.velocity:7.3f} rad/s, 模式={gripper_state.mode}, 故障码=0x{gripper_state.fault:02X}")
    else:
        print("夹爪: 未启用或未连接，已跳过")

def main():
    
    # 温度反馈需要 hightorque_robot 6.1.0 及通信板固件 >= v6.1.0。
    robot.set_state_query(QueryMode.FAULT_TEMP_POS_VEL_TQE)
    robot.send_get_motor_state_cmd()
    
    try:
        time.sleep(1)  # 每0.5秒更新一次
        while True:
            print_robot_state(robot)
            time.sleep(0.02)  # 每0.5秒更新一次
            
    except KeyboardInterrupt:
        robot.set_brake()
        print("\n\n程序被中断")
    except Exception as e:
        robot.set_brake()
        print(f"\n错误: {e}")
    finally:
        robot.set_brake()
        print("\n\n所有电机已停止")

if __name__ == "__main__":
    robot = Panthera()
    robot.send_get_motor_state_cmd()
    robot.send_get_motor_state_cmd()
    robot.send_get_motor_state_cmd()
    main()
