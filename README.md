# Panthera-HT SDK V2.0

[![en](https://img.shields.io/badge/lang-English-blue.svg)](#english)[![中文](https://img.shields.io/badge/lang-简体中文-brown.svg)](#中文) 


<div id="中文"></div>

## 中文

**Panthera-HT SDK V2.0** 是 Panthera-HT 六轴机械臂的官方软件开发工具包，提供 Python 机械臂高层接口与 C++/Python 电机底层接口，用于控制、运动学、动力学和轨迹规划。

### ✨ 主要特性

- **多语言支持**：Python 机械臂高层 API 和 C++/Python 电机底层 API
- **丰富的控制模式**：位置、速度、力矩和混合控制
- **先进的运动学**：正/逆运动学及完整雅可比矩阵支持
- **动力学建模**：重力补偿、摩擦力补偿和完整动力学模型
- **轨迹规划**：五次和七次多项式插值
- **主从控制**：双臂遥操作和轨迹记录/回放
- **配置结构**：使用 `robot.canport` 配置端口和电机；硬件容量以所用通信板和底层 SDK 为准

---

## 📁 仓库结构

```
Panthera-HT-V2_SDK/
├── panthera_cpp/              # hightorque_robot-v6.1.1 底层电机 SDK
├── panthera_python/           # Python SDK
├── LICENSE                    # MIT 许可证
└── README.md                  # 本文件
```

---

## 🖥️ 平台与分支

当前提供 Linux x86_64/aarch64 的电机 SDK wheel，Python 高层例程以 Linux 环境为主。底层源码另有 Windows 构建支持，不代表全部机械臂例程已完成跨平台验证。

本地项目版本为 V2.0。Git 远程地址和公开发布分支由维护者决定，旧仓库的 Windows/macOS 分支不能直接视为 V2.0 发布版本。

---

## 📦 安装

详细的安装说明请参考各语言目录下的 README：

- **C++ SDK**：参见 [panthera_cpp/hightorque_robot-v6.1.1/README.md](panthera_cpp/hightorque_robot-v6.1.1/README.md) 了解 C++ 依赖、构建说明和示例
- **Python SDK**：参见 [panthera_python/README.md](panthera_python/README.md) 了解 Python 依赖、安装和示例
- **Python 依赖清单**：[panthera_python/requirements.txt](panthera_python/requirements.txt)，可执行 `python -m pip install -r requirements.txt` 一次装齐。其中 `PyQt5`、`matplotlib`、`pynput`、`evdev` 归入可选段，`evdev` 带 `sys_platform == "linux"` 标记，仅在 Linux 生效

---

## 🔗 相关开发资源

| 仓库 | 许可证 | 说明 |
|------|--------|------|
| **[Panthera-HT_Host](https://github.com/HighTorque-Robotics/Panthera-HT_Host)** | [MIT](LICENSE) | 基于 SDK 仓库构建的 Web 上位机，支持个别例程可视化控制，并集成多种 SDK 使用示例。 |
| **[Panthera-HT_ROS2](https://github.com/HighTorque-Robotics/Panthera-HT-ROS2)** | [MIT](LICENSE) | ROS2 开发包，提供机械臂的驱动、控制与仿真支持。 |
| **[Panthera-HT_lerobot](https://github.com/HighTorque-Robotics/Panthera-HT_lerobot)** | [MIT](LICENSE) | LeRobot 集成包，支持模仿学习和机器人学习算法。 |
| **[Panthera-HT_Model](https://github.com/HighTorque-Robotics/Panthera-HT_Model)** | [MIT](LICENSE) | SolidWorks原始设计文件、钣金图、3D打印文件和物料清单（BOM）。 |

---

## 📖 文档

- [C++ SDK 文档](panthera_cpp/hightorque_robot-v6.1.1/README.md)
- [Python SDK 文档](panthera_python/README.md)
- [机器人参数](https://github.com/HighTorque-Robotics/Panthera-HT_Main/blob/main/images/parameters.jpg)

---

## 🎬 视频

- [主从遥操作打乒乓球](https://www.bilibili.com/video/BV1KprhBPE26/)
- [移植 LeRobot 数据集用于模仿学习](https://www.bilibili.com/video/BV1GLi1BqETz/)

---

## ⚠️ 免责声明

> [!WARNING]
> 如果您基于此仓库构建或开发 Panthera-HT，您将对由此给您自己或他人造成的所有身体和精神损害负全部责任。

> [!CAUTION]
> **掉电请扶好机械臂，防止其跌落。**

---

## 📝 许可证

本项目采用 [MIT 许可证](LICENSE)。

---

## 🤝 贡献

欢迎贡献！请随时提交问题和拉取请求。

---




## English

**Panthera-HT SDK V2.0** is the official software development kit for the Panthera-HT six-axis robotic arm, providing Python arm-level control, kinematics, dynamics and planning, plus C++/Python motor-level interfaces.

### ✨ Key Features

- **Multi-language Support**: Python arm-level APIs and C++/Python motor-level APIs
- **Rich Control Modes**: Position, velocity, torque, and hybrid control
- **Advanced Kinematics**: Forward and inverse kinematics with full Jacobian support
- **Dynamics Modeling**: Gravity compensation, friction compensation, and full dynamics
- **Trajectory Planning**: Quintic and septic polynomial interpolation
- **Master-Slave Control**: Bilateral teleoperation and trajectory recording/playback
- **Configuration**: Ports and motors use `robot.canport`; hardware capacity depends on the communication board and motor SDK

---

## 📁 Repository Structure

```
Panthera-HT-V2_SDK/
├── panthera_cpp/              # hightorque_robot-v6.1.1 motor SDK
├── panthera_python/           # Python SDK
├── LICENSE                    # MIT License
└── README.md                  # This file
```

---

## 🖥️ Platforms and Branches

The supplied motor SDK wheels target Linux x86_64/aarch64, and the arm examples primarily target Linux. The motor SDK source also supports Windows builds; this does not establish cross-platform validation of all arm examples.

This project is V2.0. Maintainers select the remote and release branches; historical Windows/macOS branches of the previous repository are not automatically V2.0 releases.

---

## 📦 Installation

For detailed installation instructions, please refer to the README in each language-specific directory:

- **C++ SDK**: See [panthera_cpp/hightorque_robot-v6.1.1/README.md](panthera_cpp/hightorque_robot-v6.1.1/README.md) for C++ dependencies, build instructions, and examples
- **Python SDK**: See [panthera_python/README.md](panthera_python/README.md) for Python dependencies, installation, and examples
- **Python dependencies**: [panthera_python/requirements.txt](panthera_python/requirements.txt); install everything with `python -m pip install -r requirements.txt`. `PyQt5`, `matplotlib`, `pynput` and `evdev` are listed in the optional section, and `evdev` carries the `sys_platform == "linux"` marker so it only applies on Linux

---

## 🔗 Related Repositories

| Repository | License | Description |
|------------|---------|-------------|
| **[Panthera-HT_Host](https://github.com/HighTorque-Robotics/Panthera-HT_Host)** | [MIT](LICENSE) | The web-based host computer, built on the SDK repository, supports visual control of individual routines and integrates various SDK usage examples. |
| **[Panthera-HT_ROS2](https://github.com/HighTorque-Robotics/Panthera-HT-ROS2)** | [MIT](LICENSE) | ROS2 development package providing driver, control, and simulation support for the robotic arm. |
| **[Panthera-HT_lerobot](https://github.com/HighTorque-Robotics/Panthera-HT_lerobot)** | [MIT](LICENSE) | LeRobot integration package supporting imitation learning and robot learning algorithms. |
| **[Panthera-HT_Model](https://github.com/HighTorque-Robotics/Panthera-HT_Model)** | [MIT](LICENSE) | SolidWorks original design files, sheet metal drawings, 3D printing files, and Bill of Materials (BOM). |

---

## 📖 Documentation

- [C++ SDK Documentation](panthera_cpp/hightorque_robot-v6.1.1/README.md)
- [Python SDK Documentation](panthera_python/README.md)
- [Robot Parameters](https://github.com/HighTorque-Robotics/Panthera-HT_Main/blob/main/images/parameters.jpg)

---

## 🎬 Videos

- [Master-Slave Teleoperation Playing Table Tennis](https://www.bilibili.com/video/BV1KprhBPE26/)
- [LeRobot Dataset Imitation Learning](https://www.bilibili.com/video/BV1GLi1BqETz/)

---

## ⚠️ Disclaimer

> [!WARNING]
> If you build or develop Panthera-HT based on this repository, you will be fully responsible for all physical and mental damages caused to you or others.

> [!CAUTION]
> **When power is lost, please support the robotic arm to prevent it from falling.**

---

## 📝 License

This project is licensed under the [MIT License](LICENSE).

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

---

<div align="center">
  <strong>Built with ❤️ by HighTorque Robotics</strong>
</div>

---
