<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-hero-dark.svg" />
  <img src="./assets/profile-hero.svg" width="100%" alt="施震 (czself) · 嵌入式软件与机器人电控：RM2027 哨兵实车 3D 导航（5–6 cm 首锁）、RM2027 重装八电机底盘、RM2026 步兵全国16/32强、AIC 智慧社区全国二等奖、Nanopb #1259 与 Gazebo Sim #4162 上游 PR 已合并。" />
</picture>

<p align="center">
  <samp>
    <a href="https://czself.github.io/resume/"><b>作品集网站 ↗</b></a>　·　
    <a href="https://czself.github.io/resume/#/resume"><b>一页简历 ↗</b></a>　·　
    <a href="https://czself.github.io/resume/#/resume/full">完整简历 ↗</a>　·　
    <a href="https://czself.github.io/resume/#/evidence">测试记录 ↗</a>　·　
    <a href="#代表工程作品">工程作品</a>　·　
    <a href="#已合入上游主干的开源贡献">开源 PR</a>
  </samp>
</p>

## 代表工程作品

<a href="https://github.com/czself/rm2027-sentry">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/card-flagship-dark.svg" />
    <img src="./assets/card-flagship.svg" width="100%" alt="RM2027 哨兵机器人 · 3D 激光定位与边转边导航：15.9 kg 倒装 Mid-360 实机部署 Point-LIO + small_gicp，首锁中位误差 5–6 cm，0.08 s 相位超前解耦边转边导航。" />
  </picture>
</a>

<p align="center">
  <a href="https://github.com/czself/RM2027-Heavy">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-heavy-dark.svg" />
      <img src="./assets/card-heavy.svg" width="49%" alt="RM2027 重装八电机底盘：单 C 板 CAN1 协同四麦轮、双履带与双后腿（MIT），378 项工况回归，履带角误差 4.88 降至 0.066 rad。" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-rm-dark.svg" />
      <img src="./assets/card-rm.svg" width="49%" alt="RM2026 步兵 9 路整车电控：全国16强 / 32强，FreeRTOS + CAN 独立集成底盘、双 GM6020 云台与发射机。" />
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://github.com/czself/stm_regis_hal">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-stm32-dark.svg" />
      <img src="./assets/card-stm32.svg" width="49%" alt="STM32 Bootloader IAP 与三通道 OTA：68 讲寄存器/HAL 双轨课程，涵盖 FreeRTOS、VTOR/MSP 跳转与 UART/CAN/LoRa 分片升级。" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/czself/smart-community">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-community-dark.svg" />
      <img src="./assets/card-community.svg" width="49%" alt="AIC 智慧社区巡检（实车 & 仿真）：全国二等奖、省赛一等奖，红外热点检测、双视角去重与原图位姿离线重放，通过 19+57 项单测。" />
    </picture>
  </a>
</p>

## 已合入上游主干的开源贡献

<p align="center">
  <a href="https://github.com/nanopb/nanopb/pull/1259">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-nanopb-dark.svg" />
      <img src="./assets/card-nanopb.svg" width="49%" alt="Nanopb PR #1259 已合并：修复 pb_walk() 嵌套遍历失败后调用方字段迭代器与栈帧未恢复问题，补齐同状态重试回归测试。" />
    </picture>
  </a>
  &nbsp;
  <a href="https://github.com/gazebosim/gz-sim/pull/4162">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-gazebo-dark.svg" />
      <img src="./assets/card-gazebo.svg" width="49%" alt="Gazebo Sim PR #4162 已合并：PIC 对象库复用 8 个系统编译产物，38 单测 / 43 集成通过，构建提速 5%–7%。" />
    </picture>
  </a>
</p>

## 核心工程能力栈

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/stack-strip-dark.svg" />
  <img src="./assets/stack-strip.svg" width="100%" alt="核心工程能力栈：嵌入式底层与固件、整车电控与自主导航、构建调试与回归体系。" />
</picture>

## 从源码看实现

<details>
<summary><b>01 · RM2027 哨兵实车 3D 边转边导航 & RM2026 步兵 9 路电控</b>（从三维重定位到车轮闭环）</summary>

<br>

- **哨兵三维定位**：在 15.9 kg 实车倒装 Livox Mid-360，部署 `Point-LIO → odom_base_bridge → cloud_to_odom → small_gicp`（去噪先验图回环 Z 抖动 **3.1 cm**）；[auto_init_pose_3d.py](https://github.com/czself/rm2027-sentry/blob/main/nav2027_real/tools/auto_init_pose_3d.py) 采用 2D 墙体相关初筛 + 3D KD-Tree 校验，实测冷启动首锁中位误差 **5–6 cm**。
- **相位超前边转边走**：[spin_cmd_mixer.py](https://github.com/czself/rm2027-sentry/blob/main/nav2027_real/tools/spin_cmd_mixer.py) 在 **3.4 rad/s** 行进自旋中引入 **0.08 s 相位超前解耦**消除画弧/螺旋，到点在健康门控下切至 **5.5 rad/s** 原地驻守；[STM32F407 下位机](https://github.com/czself/rm2027-sentry/tree/main/c-board/applications/robot/chassis) 实现 100 W 功率友好解耦，实时 `/scan` 切片（`0.12–1.20 m`）检出 20 cm 高地边缘。
- **步兵整车电控（全国16强/32强）**：在团队 FreeRTOS 框架下独立完成 [全向底盘](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/chassis)、[双轴云台](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/gimbal) 和 [发射机构](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/shoot) 9 路 CAN 电机闭环及 [指令租约与失联保护](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/command)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/control-loop-dark.svg" />
  <img src="./assets/control-loop.svg" width="100%" alt="步兵控制回路：遥控指令经过行为和电机控制，编码器与 IMU 将反馈送回闭环。" />
</picture>

</details>

<details>
<summary><b>02 · RM2027 重装八电机底盘</b>（四连杆几何 · 逐轴串级 · 378 项工况扫描）</summary>

<br>

- 单块 STM32F407 C 板经 CAN1 控制四麦轮（C620/M3508）、双前履带（J4310 MIT）与双后腿（4340 MIT），默认静默监听配合 ET08 SA 硬联锁。
- 核心源码：[四连杆几何 yz_geometry.c](https://github.com/czself/RM2027-Heavy/blob/main/YZ_Chassis/yz_geometry.c)、[逐轴串级控制 yz_cascade.c](https://github.com/czself/RM2027-Heavy/blob/main/YZ_Chassis/yz_cascade.c) 与 [精度对照报告 precision.md](https://github.com/czself/RM2027-Heavy/blob/main/review/precision.md)。
- **验证边界**：实车已完成 CAN1 八电机静态联检与四轮低速短测；离线 378 项含故障注入扫描中，串级控制将履带角误差峰值由 **4.88 rad 降至 0.066 rad**，100/150/200 mm 三档上阶双腿角差约 0.022°（新版串级与带载上阶待实车验收）。

</details>

<details>
<summary><b>03 · STM32F103 68 讲双轨实验课 & Bootloader / 三通道 OTA</b>（社团实训验证）</summary>

<br>

- 独立编写并实板验证 [68 讲中文实验课（00–67）](https://github.com/czself/stm_regis_hal)，每讲均提供 `reg/` 与 `hal/` 双工程对照。
- 重点专题：[第 60 讲 DMA 双缓冲通知 FreeRTOS 任务](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/60_freertos_adc_dma)、[第 63 讲 Bootloader IAP（Flash 分区 / VTOR / MSP 跳转）](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/63_bootloader_iap)、[第 67 讲 UART / CAN / LoRa 三通道分片 OTA](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/67_multichannel_ota)。

</details>

<details>
<summary><b>04 · AIC 智慧社区巡检（全国二等奖 / 省赛一等奖）</b>（仿真导航 & 国赛实车多模态感知）</summary>

<br>

- 省赛 [Gazebo 仿真](https://github.com/czself/smart-community/tree/main/sim) 完成十点巡检与交规门控（隔离 Py3.8 ROS 与 Py3.12 PaddleOCR/YOLO），获**省赛一等奖**。
- 国赛 MO-ASSEMBOTS-X 实车实现 [亮灯饱和中心判据](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/light_white.py)、[停车区双视角按方位去重](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/bikes.py)、[红外逐层热点检测](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/thermal.py) 及 [原图位姿异步留存重放](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/raw_frames.py)，通过 **19 项仿真 + 57 项实车离线单测**，获**全国二等奖**。

</details>

## 其他公开仓库

| 仓库 | 方向与亮点 |
| :--- | :--- |
| [czself/gimbal](https://github.com/czself/gimbal) | STM32F407 + BMI088 + 双 GM6020 云台，Mahony AHRS、串级 PID 与 [漂移/振荡调试记录](https://github.com/czself/gimbal/blob/main/DEBUG_LOG.md) |
| [czself/forma-f3d](https://github.com/czself/forma-f3d) | Linux 下测量 STEP 孔位并导出安装坐标至 URDF，关联器件手册与离线日志 |
| [czself/fly](https://github.com/czself/fly) | STM32F103 四旋翼飞控工程：IMU、光流、ToF 与无线输入（附 7 课示例，公开版默认虚拟混控） |
| [czself/TinyVim-IDE](https://github.com/czself/TinyVim-IDE) | Rust 轻量终端 IDE（Ratatui / Crossterm），支持 C/C++ 编译运行与多平台 CI 发布 |
| [czself/robot_web_team](https://github.com/czself/robot_web_team) | YZ Control 战队官网与队员门户（Next.js / React / TypeScript） |
| [czself/my-projects](https://github.com/czself/my-projects) | CSV 上的 SQL 子集实现、Qt 网络客户端与 Python 断点调试 |

---

<p align="center">
  <samp>
    <b>求职意向</b>：嵌入式软件 / 机器人电控实习（可立即到岗 · 城市不限）<br>
    <b>荣誉资质</b>：RoboMaster 1v1 全国16强 · 3v3 全国32强 · AIC 智慧社区全国二等奖（省赛一等奖） · 全国计算机等级考试二级<br>
    <a href="mailto:3421798408@qq.com">3421798408@qq.com</a>　·　<a href="https://czself.github.io/resume/">作品集网站 ↗</a>　·　<a href="https://gitee.com/sz___sz">Gitee ↗</a>
  </samp>
</p>
