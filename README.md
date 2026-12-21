<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-hero-dark.svg" />
  <img src="./assets/profile-hero.svg" width="100%" alt="施震 · 嵌入式软件与机器人电控。豫章师范学院软件工程 2029 届，机器人社团创始人。RoboMaster 步兵整车电控，1v1 全国 16 强、3v3 全国 32 强。" />
</picture>

<p align="center">
  <a href="https://czself.github.io/resume/#/resume"><b>一页简历</b></a> ·
  <a href="https://czself.github.io/resume/#/resume/full">完整简历</a> ·
  <a href="https://czself.github.io/resume/">作品集</a> ·
  <a href="https://czself.github.io/resume/#/evidence">测试记录</a>
</p>

我用 C/C++ 和 FreeRTOS 控制步兵的 9 路电机，也用 ROS 2 让哨兵在底盘自旋时跟踪路径。我把社团培训中的实验整理成了 68 讲 STM32 课程。**正在寻找嵌入式软件或机器人电控实习，可立即到岗，城市不限。**

## 代表项目

<p align="center">
  <a href="https://github.com/czself/rm2027-sentry">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-rm-dark.svg" />
      <img src="./assets/card-rm.svg" width="404" alt="RM2027 哨兵。15.9 kg 实车三维定位，首次定位误差中位数约 5–6 cm，底盘自旋时跟踪路径。" />
    </picture>
  </a>
  <a href="https://github.com/czself/stm_regis_hal">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-stm32-dark.svg" />
      <img src="./assets/card-stm32.svg" width="404" alt="68 讲 STM32 寄存器与 HAL 对照实验，从 GPIO、FreeRTOS 到三通道固件升级。" />
    </picture>
  </a>
  <a href="https://github.com/czself/smart-community">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-community-dark.svg" />
      <img src="./assets/card-community.svg" width="404" alt="AIC 智慧社区巡检。省赛一等奖、全国二等奖，实车双视角去重、红外检测和离线回放。" />
    </picture>
  </a>
  <a href="https://github.com/czself/RM2027-Heavy">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/card-heavy-dark.svg" />
      <img src="./assets/card-heavy.svg" width="404" alt="RM2027 重装八电机底盘。实车验证四轮低速运动，离线仿真三档台阶。" />
    </picture>
  </a>
</p>

## 已合并的开源贡献

- **[Nanopb #1259](https://github.com/nanopb/nanopb/pull/1259) · 嵌入式 C**　修复 `pb_walk()` 在嵌套遍历失败后没有恢复调用方状态的问题。出错时按入口深度退栈，回归测试验证调用方可复用原状态重试。[查看修复和回归测试](https://github.com/nanopb/nanopb/pull/1259/files)
- **[Gazebo Sim #4162](https://github.com/gazebosim/gz-sim/pull/4162) · CMake**　让 8 个系统的插件和单元测试共享目标文件，同一份实现从编译两次减为一次。通过 38 项单测和 43 项集成测试。[维护者在自己的机器上测得构建耗时降低 5% 至 7%](https://github.com/gazebosim/gz-sim/pull/4162#pullrequestreview-5763803785)。

## 从源码看实现

<details>
<summary><b>01 · RoboMaster 哨兵与步兵</b>　从三维重定位到车轮控制</summary>

- **哨兵定位。** 在 15.9 kg 实车上倒装 Livox Mid-360，使用 Point-LIO 和 small_gicp 做三维定位。[全局初始化](https://github.com/czself/rm2027-sentry/blob/main/nav2027_real/tools/auto_init_pose_3d.py)先做二维墙体匹配，再做三维 KD-Tree 校验。在实扫场地图上，首次定位误差中位数约为 5–6 cm。
- **边转边走。** [速度合成节点](https://github.com/czself/rm2027-sentry/blob/main/nav2027_real/tools/spin_cmd_mixer.py)处理 Nav2 平移速度与底盘自旋角速度，[STM32F407 固件](https://github.com/czself/rm2027-sentry/tree/main/c-board/applications/robot/chassis)把指令分配到四个全向轮。[团队仿真仓库](https://github.com/totrytakeoff/RM2027)
- **步兵电控。** 在团队 FreeRTOS 框架下完成 [全向底盘](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/chassis)、[双轴云台](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/gimbal)和[发射机构](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/shoot)的控制应用，通过 CAN 控制 9 路电机，并处理[指令过期和反馈超时](https://github.com/totrytakeoff/RM2026/tree/refactor/infantry-freertos/applications/infantry/command)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/control-loop-dark.svg" />
  <img src="./assets/control-loop.svg" width="100%" alt="步兵控制回路。遥控指令经过行为和电机控制，编码器与 IMU 将反馈送回闭环。" />
</picture>

</details>

<details>
<summary><b>02 · STM32F103 实验课</b>　从同一个 GPIO 实验到三通道固件升级</summary>

我为机器人社团编写了 [68 讲中文实验课](https://github.com/czself/stm_regis_hal)。每讲都能对照 `reg/` 和 `hal/` 两个工程，检查同一外设的寄存器配置和 HAL 调用。

- [第 60 讲](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/60_freertos_adc_dma)用 DMA 半满和全满中断通知 FreeRTOS 任务，再由任务处理 ADC 采样值。
- [第 63 讲](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/63_bootloader_iap)拆解 Flash 分区、VTOR 重映射和 MSP 跳转。[第 67 讲](https://github.com/czself/stm_regis_hal/tree/main/stm32_full/67_multichannel_ota)在同一个 Bootloader 中处理 UART、CAN 与 LoRa 的升级数据。

</details>

<details>
<summary><b>03 · AIC 智慧社区巡检</b>　如何减少双视角重复计数</summary>

省赛在 [Gazebo 仿真](https://github.com/czself/smart-community/tree/main/sim)中完成十点巡检，获省赛一等奖。国赛使用 MO-ASSEMBOTS-X 实车，获全国二等奖。

两个视角可能拍到同一辆车。[停车区识别](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/bikes.py)按方位合并重复目标，另用[红外图像](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/vision/thermal.py)定位热异常。练习时[异步保存原图和位姿](https://github.com/czself/smart-community/blob/main/car/sc/finals_ws/src/sc_finals/src/sc_finals/raw_frames.py)，方便离线复查。首次公开版本通过 19 项仿真逻辑测试和 57 项实车源码离线测试。

</details>

<details>
<summary><b>04 · RoboMaster 重装底盘</b>　如何对照八台电机的目标与反馈</summary>

四个麦轮、两条前履带和两条后腿共用一块 C 板。根据[四连杆几何](https://github.com/czself/RM2027-Heavy/blob/main/YZ_Chassis/yz_geometry.c)和[逐轴串级控制](https://github.com/czself/RM2027-Heavy/blob/main/YZ_Chassis/yz_cascade.c)计算运动目标，使用[对照工具](https://github.com/czself/RM2027-Heavy/blob/main/review/precision.md)复核每台电机的角度与速度。

实车完成八电机静态联检和四轮低速短测。100、150、200 mm 三档上阶结果来自离线仿真，带载上阶仍待实车验收。

</details>

## 其他作品

| 项目 | 可以直接查看的实现 |
| --- | --- |
| [双轴云台](https://github.com/czself/gimbal) | BMI088 姿态解算、GM6020 串级 PID，以及 CAN 反馈 ID 和 Yaw 漂移的[调试记录](https://github.com/czself/gimbal/blob/main/DEBUG_LOG.md) |
| [Forma + F3D](https://github.com/czself/forma-f3d) | 在 Linux 上测量 STEP 孔位，把安装坐标导出到 URDF，关联器件手册与离线日志 |
| [F22 飞控](https://github.com/czself/fly) | IMU、光流、ToF 与无线任务输入，附 7 课示例。公开版本采用虚拟混控，关闭电机输出 |
| [TinyVim](https://github.com/czself/TinyVim-IDE) | Rust 终端 IDE，支持 C/C++ 编译、Python 检查和真实终端交互 |
| [YZ Control 队员门户](https://github.com/czself/robot_web_team) | Next.js 战队官网，处理招新、留言审核与角色权限 |
| [课程设计](https://github.com/czself/my-projects) | CSV 上的 SQL 子集实现、Qt 网络客户端与 Python 断点调试 |

[作品集源码](https://github.com/czself/resume) · [Gitee](https://gitee.com/sz___sz) · [邮件联系](mailto:3421798408sz@gmail.com)
