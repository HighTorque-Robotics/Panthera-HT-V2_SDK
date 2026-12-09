# 高扭矩机器人电机控制 Python 接口

本文对应仓库提供的 hightorque_robot 6.1.1 底层 SDK。高层机械臂接口见 [Python SDK README](../../README.md)。底层的 `pos_vel_MAXtqe` 与高层 `Joint_Pos_Vel` 不同：前者接收最大扭矩，后者使用 PVA（位置、速度、加速度）。

## 安装

推荐使用 `motor_whl/` 中匹配 Python 版本及架构的 wheel。从 `panthera_python/` 执行，例如 Python 3.10 / x86_64：

```bash
python -m pip install motor_whl/hightorque_robot-6.1.1-cp310-cp310-linux_x86_64.whl
```

从源码构建时，在激活的 Python 环境中，从仓库根目录执行：

```bash
sudo apt-get update
sudo apt-get install -y build-essential cmake
python -m pip install -U pip
python -m pip install ./panthera_cpp/hightorque_robot-v6.1.1/tools/python-build/python
```

构建系统会安装 scikit-build-core、pybind11 等构建依赖，并同时编译 SDK 核心库和 Python 扩展。serial、yaml-cpp 源码已包含在工程中。旧 `motor_cpp` 路径和 `panthera_python/setup.py` 安装方式不适用于当前目录结构。

## 基础示例

以下示例从 `panthera_python/scripts/motor_example/` 运行，构造机器人会连接硬件。例程通过 `create_robot()` 读取现有 `Follower.yaml` 中的 `robot.param_file`，也可将路径替换为 `Leader.yaml`。函数在初始化时自动生成并清理底层 SDK 所需的临时入口，无需维护额外 YAML。配置包含的所有电机都会被初始化；底层接口不处理高层 YAML 的可选夹爪裁剪逻辑。

```python
import time
from sdk_config import create_robot

robot = create_robot("../../robot_param/Follower.yaml")
motors = robot.motors
print(f"机器人: {robot.params.robot_name}, 电机数量: {len(motors)}")
motor = motors[0]

try:
    motor.pos_vel_acc(pos=0.5, vel=0.5, acc=2.0)
    robot.send()
    # 请求是异步的；等待后读取快照，不保证固定延时内一定收到新反馈。
    robot.request_motor_state()
    time.sleep(0.05)
    state = motor.get_motor_state()
    print(f"电机 {motor.get_id()}: pos={state.position}, vel={state.velocity}, torque={state.torque}")
finally:
    robot.brake()
    robot.send()
```

位置、速度、加速度单位分别为 rad、rad/s、rad/s²。若需要位置＋速度＋最大扭矩模式，可将上面的控制命令改为：

```python
motor.pos_vel_MAXtqe(pos=0.5, vel=0.5, max_tqe=3.0)  # 最大扭矩单位 Nm
robot.send()
```

底层示例中的固定参数仅展示调用格式。高层 `Panthera.Joint_Pos_Vel(pos, vel, acc=None)` 的第三参数是加速度，不能把最大扭矩数组传给它。

## API 参考

### Robot

- `Robot(config_path)`：底层构造函数要求入口包含顶层 `param_file`；本目录例程使用 `create_robot(config_path)` 适配 Follower/Leader 配置。
- `motors`：电机句柄列表。
- `can_ports`：CAN 端口列表。
- `params`：解析后的机器人参数。
- `send()`：发送缓存的控制命令。
- `request_motor_state()`：请求异步状态反馈。
- `set_state_query(query)`：设置反馈字段。
- `stop()`、`brake()`、`reset()`：缓存全部电机的停止、阻尼、重启命令，随后调用 `send()`。
- `motor_zero_pos_reset()`：电机零位复位；应按实际标定流程使用。

### Motor

- `position(pos)`、`velocity(vel)`、`torque(tqe)`：位置、速度、力矩控制。
- `vel_acc(vel, acc)`：速度＋加速度。
- `pos_vel_acc(pos, vel, acc)`：位置＋速度＋加速度。
- `pos_vel_MAXtqe(pos, vel, max_tqe)`：位置＋速度＋最大扭矩。
- `pos_vel_tqe_kp_kd(pos, vel, tqe, kp, kd)`：五参数 MIT 控制。
- `get_motor_state()`：读取状态快照。
- `request_motor_state()`：请求该电机反馈。
- `get_id()`：电机 ID。
- `stop()`、`brake()`、`reset()`：控制命令，随后通过所属机器人 `send()` 发送。

### MotorState

常用字段为 `mode`、`fault`、`position`、`velocity`、`torque`、`temp_mos`，另有 `num`、`fw_version`、`model`、`name`、`flag`。电机 ID 使用 `motor.get_id()` 获取，状态不提供旧版 `ID`、`Kp`、`Kd` 字段。

温度需启用 `QueryMode.FAULT_TEMP_POS_VEL_TQE`，并使用支持该反馈模式的通信板固件。

当前绑定不提供旧版 `lcm_enable()`、`set_timeout()`、`voltage()`、`current()`、`pos_vel_kp_kd()`。`05_voltage_control.py` 和 `06_current_control.py` 已停用，会提示不支持并在连接硬件前退出。其余例程已使用当前 SDK 接口。

## 故障排除

检查当前环境安装的 SDK：

```bash
python -c "import hightorque_robot as h; print(h.__version__); print(h.__file__)"
```

确认 wheel 与当前 Python 和 CPU 架构一致。如需源码构建，使用上面的新工程路径。

串口权限可通过用户组配置，重新登录后生效：

```bash
sudo usermod -a -G dialout "$USER"
```

## 许可证

MIT License
