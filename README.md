<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-hero-dark.svg" />
  <img src="./assets/profile-hero.svg" width="100%" alt="施震 (czself) · 嵌入式软件与机器人电控：RM2026 步兵整车电控（全国16强/32强）、Gazebo Sim PR #4162 上游合并、68 讲 STM32 双轨与 OTA 课程、AIC 智慧社区省赛一等奖与全国二等奖。" />
</picture>

<p align="center">
  <samp>
    <a href="https://czself.github.io/resume/#/resume"><b>在线简历 ↗</b></a>　·　
    <a href="https://czself.github.io/resume/"><b>作品集网站 ↗</b></a>　·　
    <a href="#核心项目">01 核心项目</a>　·　
    <a href="#技术栈">02 技术栈</a>　·　
    <a href="#架构与验证">03 架构与验证</a>
  </samp>
</p>

## 核心项目

<p align="center">
  <a href="https://github.com/totrytakeoff/RM2027">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-rm-dark.svg" />
      <img src="./assets/card-rm.svg" width="49%" alt="RM2026 步兵 & RM2027 哨兵：9 路电机整车电控独立开发，全国16强/32强，现推进 ROS2 自瞄与导航集成。" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/gazebosim/gz-sim/pull/4162">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-gazebo-dark.svg" />
      <img src="./assets/card-gazebo.svg" width="49%" alt="Gazebo Sim PR #4162：CMake PIC 对象库复用 8 个系统编译产物，已合入上游 main，构建提速 5%–7%。" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/czself/stm_regis_hal">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-stm32-dark.svg" />
      <img src="./assets/card-stm32.svg" width="49%" alt="STM32 寄存器/HAL 双轨课程 & OTA：68 讲社团培训教材，涵盖 FreeRTOS、Bootloader IAP 与 UART/CAN/LoRa 三通道 OTA。" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/czself/smart-community">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-community-dark.svg" />
      <img src="./assets/card-community.svg" width="49%" alt="智慧社区巡检（省赛仿真 & 国赛实车）：ROS Noetic / Gazebo 省赛一等奖、全国二等奖，MO-ASSEMBOTS-X 实车红外与视觉系统，通过 19+57 项测试。" />
    </picture>
  </a>
</p>

## 技术栈

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-strip-dark.svg" />
  <img src="./assets/stack-strip.svg" width="100%" alt="技术栈总览：嵌入式底层与固件、整车电控与机器人软件、构建调试与验证体系。" />
</picture>

## 架构与验证

<details>
<summary><b>01 · RM2026 / RM2027 整车控制架构与源码入口</b>（底盘 · 云台 · 发射 · FreeRTOS · 自瞄/导航）</summary>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/control-loop-dark.svg" />
  <img src="./assets/control-loop.svg" width="100%" alt="步兵控制链路：遥控输入到机器人行为，再到 PID 与 CAN 电机执行；编码器和 IMU 反馈进入闭环。" />
</picture>

| 模块 | 核心实现与源码 |
| :--- | :--- |
| **全向底盘** | 四轮全向逆解、云台/车体系转换、小陀螺旋转优先轮速分配 · [源码](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/chassis) |
| **双轴云台** | BMI088 / EKF + 双 GM6020 串级 PID、基座转速估计与 Yaw 电流前馈、Pitch 软限位 · [源码](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/gimbal) |
| **发射机构** | 摩擦轮双阈值就绪门控、单发请求锁存、连发堵转限时反转重试与失败锁止 · [源码](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/shoot) |
| **系统安全** | FreeRTOS 姿态快照与命令邮箱、命令租约、反馈超时与遥控失联保护 · [源码](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/command) |
| **哨兵进阶** | ROS2 海康相机自瞄适配（UART/DMA + CRC16）；Point-LIO / small_gicp + Nav2（ThetaStar / PB OmniPID / CollisionMonitor）Gazebo 0.3/0.5/0.8 m/s 分档仿真 · [仓库](https://github.com/totrytakeoff/RM2027) |

</details>

<details>
<summary><b>02 · STM32 68 讲双轨课程 & Bootloader / 三通道 OTA</b>（社团培训实战验证）</summary>

<br>

- **寄存器 + HAL 双轨对照**：编号 `00–67` 共 68 讲完整中文讲义与可编译工程，全部技术栈经实验验证并用于机器人社团日常授课。
- **FreeRTOS 深度实践**：任务调度、队列、信号量、优先级继承互斥量、事件组、任务通知、heap 内存管理、Tickless 低功耗及 ADC+DMA 任务化。
- **Bootloader IAP 与多通道 OTA**：[63 讲 Bootloader](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/63_bootloader_iap)（Flash 分区、VTOR 重映射、MSP 跳转）、[64 讲串口 OTA](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/64_uart_ota)（CRC16/CRC32 与 Python 上位机）、[67 讲三通道 OTA](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/67_multichannel_ota)（UART / CAN / LoRa 分片重组）。

</details>

<details>
<summary><b>03 · 智慧社区巡检（省赛 Gazebo 仿真 & 国赛 MO-ASSEMBOTS-X 实车）</b></summary>

<br>

- **省赛仿真（省赛一等奖）· 总决赛全国二等奖**：ROS Noetic + Gazebo Classic，集成 GMapping / AMCL / Navfn、C++ `ForwardPathFollower` 与速度门控（白线禁行、绿灯放行），打通 Py3.8 ROS 与 Py3.12 PaddleOCR / YOLO 跨环境接口。
- **国赛实车（MO-ASSEMBOTS-X）**：站点导航调度、用时预算与裁判上报；实现 [亮灯饱和中心判据](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/light_white.py)、[停车区双视角按方位去重](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/bikes.py)、[红外逐层热点检测](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/thermal.py) 及 [原图位姿异步留存重放](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/raw_frames.py)。
- **离线验证**：通过 **19 项省赛仿真测试** 与 **57 项国赛实车源码测试**。

</details>

## 更多仓库

| 仓库 | 方向与亮点 |
| :--- | :--- |
| [czself/gimbal](https://github.com/czself/gimbal) | STM32F407 + BMI088 + 双 GM6020 云台，Mahony AHRS、串级 PID、CAN 与 VOFA+ 调试日志 |
| [czself/fly](https://github.com/czself/fly) | STM32F103 四旋翼飞控工程：HAL、ToF 与光流、无线链路测试 |
| [czself/TinyVim-IDE](https://github.com/czself/TinyVim-IDE) | Rust 轻量终端 IDE（Ratatui / Crossterm），支持 C/C++ 编译运行与多平台 CI 发布 |
| [czself/robot_web_team](https://github.com/czself/robot_web_team) | YZ Control 战队官网与队员门户（Next.js / React / TypeScript） |

---

<p align="center">
  <samp>
    <b>求职意向</b>：嵌入式软件 / 机器人电控实习（可立即到岗 · 城市不限）<br>
    <b>荣誉资质</b>：RoboMaster 1v1 全国16强 · 3v3 全国32强 · AIC 智慧社区省赛一等奖 · 全国二等奖 · 全国计算机等级考试二级<br>
    <a href="mailto:3421798408sz@gmail.com">3421798408sz@gmail.com</a>　·　<a href="https://czself.github.io/resume/">作品集网站 ↗</a>　·　<a href="https://gitee.com/sz___sz">Gitee ↗</a>
  </samp>
</p>
