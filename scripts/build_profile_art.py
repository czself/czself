"""Generate Swiss Editorial light & dark SVG artwork for github.com/czself.

Visually unified with https://czself.github.io/resume/:
- Light theme: warm gallery alabaster (#f8f8f6), crisp white cards (#ffffff),
  obsidian ink (#0f172a), Swiss cobalt accent (#0f4c81), emerald status (#047857).
- Dark theme: refined obsidian (#0b0f17), elevated slate (#111827), crisp light ink,
  clean sky/emerald accents — zero heavy box-in-box clutter.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"


def text(x, y, value, size=16, fill="ink", weight=400, font=SANS, spacing=None, anchor=None):
    attrs = [
        f'x="{x}"',
        f'y="{y}"',
        f'fill="{P[fill]}"',
        f'font-family="{font}"',
        f'font-size="{size}"',
        f'font-weight="{weight}"',
    ]
    if spacing is not None:
        attrs.append(f'letter-spacing="{spacing}"')
    if anchor is not None:
        attrs.append(f'text-anchor="{anchor}"')
    return f'<text {" ".join(attrs)}>{escape(value)}</text>'


def line(x1, y1, x2, y2, color="line", width=1):
    d = f"M{x1} {y1}H{x2}" if y1 == y2 else (f"M{x1} {y1}V{y2}" if x1 == x2 else f"M{x1} {y1}L{x2} {y2}")
    return f'<path d="{d}" stroke="{P[color]}" stroke-width="{width}"/>'


def save(name, width, height, title, desc, defs, elements):
    defs_block = f"<defs>\n{chr(10).join(defs)}\n</defs>\n" if defs else ""
    body = "\n".join(elements)
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f"<title id=\"title\">{escape(title)}</title>\n"
        f"<desc id=\"desc\">{escape(desc)}</desc>\n"
        f"{defs_block}{body}\n</svg>\n"
    )
    (OUT / f"{name}{suffix}.svg").write_text(svg, encoding="utf-8")


def pill(x, y, label, bg="subtle", fg="ink_soft", stroke=None, height=24, font_size=11):
    units = sum(1.68 if ord(ch) > 127 else 1.0 for ch in label)
    w = max(54, int(units * (font_size * 0.68) + 20))
    st = f' stroke="{P[stroke]}"' if stroke else ""
    return w, (
        f'<rect x="{x}" y="{y}" width="{w}" height="{height}" rx="6" fill="{P[bg]}"{st}/>'
        + text(x + w / 2, y + height * 0.68, label, font_size, fg, 500, MONO, anchor="middle")
    )


def badge_right(x_right, y, label, bg="accent_soft", fg="accent", stroke=None):
    units = sum(1.65 if ord(ch) > 127 else 1.0 for ch in label)
    w = max(68, int(units * 7.2 + 20))
    x = x_right - w
    st = f' stroke="{P[stroke]}"' if stroke else ""
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{P[bg]}"{st}/>'
        + text(x + w / 2, y + 16, label, 11, fg, 600, SANS, anchor="middle")
    )


for dark in (False, True):
    suffix = "-dark" if dark else ""
    P = (
        {
            "canvas": "#0b0f17",
            "surface": "#111827",
            "subtle": "#182234",
            "ink": "#f4f7fb",
            "ink_soft": "#cbd5e1",
            "muted": "#8b9ab0",
            "line": "#1f2b3f",
            "line_strong": "#334460",
            "accent": "#38bdf8",
            "accent_soft": "#0e2438",
            "emerald": "#34d399",
            "emerald_soft": "#0a2720",
            "emerald_line": "#145340",
            "pipe_bg": "#080c14",
            "pipe_fg": "#f1f5f9",
            "pipe_arrow": "#38bdf8",
        }
        if dark
        else {
            "canvas": "#f8f8f6",
            "surface": "#ffffff",
            "subtle": "#f1f4f8",
            "ink": "#0f172a",
            "ink_soft": "#334155",
            "muted": "#64748b",
            "line": "#e4e8ef",
            "line_strong": "#0f172a",
            "accent": "#0f4c81",
            "accent_soft": "#edf4fb",
            "emerald": "#047857",
            "emerald_soft": "#ecfdf5",
            "emerald_line": "#a7f3d0",
            "pipe_bg": "#0f172a",
            "pipe_fg": "#f8fafc",
            "pipe_arrow": "#60a5fa",
        }
    )

    # ── 1. Swiss Editorial Hero (1200 x 356) ───────────────────────────────────
    hero_defs = []
    hero = [
        f'<rect x="1" y="1" width="1198" height="354" rx="18" fill="{P["canvas"]}" stroke="{P["line"]}"/>',
        # Top subtle accent bar
        f'<rect x="44" y="1" width="96" height="3" rx="1.5" fill="{P["accent"]}"/>',
        # Live availability pill
        f'<rect x="44" y="34" width="318" height="28" rx="14" fill="{P["emerald_soft"]}" stroke="{P["emerald_line"]}"/>',
        f'<circle cx="62" cy="48" r="4" fill="{P["emerald"]}"/>',
        text(76, 52.5, "可立即到岗 · 嵌入式软件 / 机器人电控实习", 12, "emerald", 600, SANS),
        # Display Name
        text(44, 134, "施震", 58, "ink", 800, SANS, -1.5),
        text(176, 132, "Shi Zhen  ·  @czself", 22, "muted", 400, MONO, -0.3),
        # Slogan & Bio
        text(44, 178, "从 STM32 底层固件，到整车实时控制与实车 3D 导航。", 21, "ink", 600, SANS, -0.2),
        text(44, 214, "豫章师范学院 · 软件工程本科（2029届） · 机器人社团创始人 · 68 讲 STM32 双轨课程作者", 13.5, "ink_soft", 400),
        text(44, 240, "独立交付步兵、哨兵实车 3D 导航与重装八电机底盘，合入 Nanopb 与 Gazebo 上游 PR。", 13.5, "muted", 400),
        # Bottom editorial rule + clean meta links hint
        line(44, 278, 636, 278, "line"),
        text(44, 306, "ONLINE PORTFOLIO", 10, "muted", 600, MONO, 1.0),
        text(44, 326, "czself.github.io/resume", 13.5, "accent", 600, MONO),
        text(286, 306, "LOCATION & SCHEDULE", 10, "muted", 600, MONO, 1.0),
        text(286, 326, "城市不限 · 实习周期可配合", 13.5, "ink_soft", 500),
        # Right Column: Hairline Verified Engineering Proof Ledger (no inner boxes!)
        text(692, 52, "VERIFIED ENGINEERING PROOF", 10.5, "muted", 600, MONO, 1.1),
        text(1156, 52, "2025 – 2026", 10.5, "muted", 500, MONO, 0.5, anchor="end"),
        line(692, 64, 1156, 64, "line_strong", 1.4),
    ]

    ledger = [
        ("5–6 cm", "RM2027 哨兵实车首锁", "15.9 kg 倒装 Mid-360 · 0.08 s 边转边导航"),
        ("8 轴 CAN1", "RM2027 重装八电机底盘", "四连杆逐轴串级 · 378 项工况回归"),
        ("16强 / 32强", "RoboMaster 步兵电控", "9 路电机 FreeRTOS 整车独立交付"),
        ("2 PRs", "上游开源主干已合入", "Nanopb #1259 (C) · Gazebo Sim #4162"),
        ("全国二等", "AIC 智慧社区实车巡检", "省赛一等奖 · 76 项离线单测验证"),
    ]
    for i, (metric, title_t, note_t) in enumerate(ledger):
        ry = 94 + i * 52
        hero.extend([
            text(692, ry, metric, 15.5, "accent", 700, MONO),
            text(814, ry - 2, title_t, 14, "ink", 600, SANS),
            text(814, ry + 16, note_t, 11.5, "muted", 400, SANS),
        ])
        if i < len(ledger) - 1:
            hero.append(line(692, ry + 28, 1156, ry + 28, "line"))

    save(
        "profile-hero",
        1200,
        356,
        "施震 (czself) · 嵌入式软件与机器人电控",
        "豫章师范学院软件工程 2029 届，RM2027 哨兵实车 3D 导航、RM2027 重装八电机底盘、RM2026 步兵全国16/32强、Nanopb & Gazebo Sim 双上游 PR 已合入。",
        hero_defs,
        hero,
    )

    # ── 2. Full-Width Flagship Banner Card (1200 x 216) ────────────────────────
    flagship = [
        f'<rect x="1" y="1" width="1198" height="214" rx="16" fill="{P["surface"]}" stroke="{P["line"]}"/>',
        f'<rect x="28" y="24" width="174" height="24" rx="12" fill="{P["accent_soft"]}"/>',
        text(115, 40, "01 / FLAGSHIP · 实车全栈", 11, "accent", 600, MONO, 0.3, anchor="middle"),
        text(214, 40, "2026.10 – 至今  ·  github.com/czself/rm2027-sentry", 11.5, "muted", 500, MONO),
        text(28, 82, "RM2027 哨兵机器人 · 3D 激光定位与边转边导航", 23, "ink", 700, SANS, -0.3),
        text(28, 114, "15.9 kg 倒装 Mid-360 实机部署 Point-LIO + small_gicp（回环 Z 抖动 3.1 cm），自研全局首锁 5–6 cm。", 13.5, "ink_soft", 400),
        text(28, 138, "自研 spin_cmd_mixer 在 3.4 rad/s 小陀螺加入 0.08 s 相位超前解耦消除画弧/螺旋，到点切 5.5 rad/s 驻守。", 13.5, "muted", 400),
        # Right Telemetry Panel
        f'<rect x="744" y="22" width="428" height="172" rx="12" fill="{P["subtle"]}" stroke="{P["line"]}"/>',
        text(764, 43, "REAL-ROBOT TELEMETRY", 10, "muted", 600, MONO, 0.9),
        text(1152, 43, "ROS 2 HUMBLE + F407", 10, "accent", 600, MONO, 0.5, anchor="end"),
    ]
    tcells = [
        (764, 54, "整车质量 / 功率限", "15.9 kg · 100 W"),
        (964, 54, "全局自动首锁中位误差", "5–6 cm"),
        (764, 108, "行进 / 原地驻守自旋", "3.4 / 5.5 rad/s"),
        (964, 108, "解耦超前 / 回环 Z 抖动", "0.08 s · 3.1 cm"),
    ]
    for cx, cy, lbl, val in tcells:
        flagship.extend([
            f'<rect x="{cx}" y="{cy}" width="188" height="46" rx="8" fill="{P["surface"]}" stroke="{P["line"]}"/>',
            text(cx + 12, cy + 17, lbl, 10.5, "muted", 400),
            text(cx + 12, cy + 36, val, 13.5, "ink", 700, MONO),
        ])
    flagship.extend([
        f'<rect x="764" y="162" width="388" height="24" rx="6" fill="{P["pipe_bg"]}"/>',
        text(958, 178, "Mid-360 → Point-LIO → small_gicp → spin_cmd_mixer → C-Board", 10, "pipe_fg", 600, MONO, anchor="middle"),
    ])
    px = 28
    for tag in ["ROS 2 Humble", "Livox Mid-360", "Point-LIO", "small_gicp", "STM32F407"]:
        w, p_svg = pill(px, 164, tag)
        flagship.append(p_svg)
        px += w + 8
    flagship.append(text(712, 180, "查看源码 ↗", 12, "accent", 600, SANS, anchor="end"))
    save(
        "card-flagship",
        1200,
        216,
        "RM2027 哨兵机器人 · 3D 激光定位与边转边导航",
        "15.9 kg 倒装 Mid-360 实机 3D 定位（5–6 cm 首锁）与 0.08 s 相位超前边转边导航。",
        [],
        flagship,
    )

    # ── 3. Four 2x2 Project Cards (590 x 204) ──────────────────────────────────
    cards = [
        (
            "card-heavy",
            "02 / 8-AXIS CHASSIS",
            "378 项工况回归",
            "RM2027 重装八电机底盘",
            "单 C 板 CAN1 协同 4 麦轮 + 2 前履带 + 2 后腿（MIT），",
            "四连杆串级将离线履带角误差由 4.88 rad 压至 0.066 rad。",
            ["STM32F407", "CAN1 8 轴", "MIT 协议", "四连杆"],
        ),
        (
            "card-rm",
            "03 / FULL-VEHICLE",
            "全国 16 强 / 32 强",
            "RM2026 步兵 9 路整车电控",
            "FreeRTOS 独立集成全向底盘、双 GM6020 云台与发射机，",
            "含旋转优先分配、Yaw 电流前馈、堵转重试与失联保护。",
            ["FreeRTOS", "CAN 9 路", "串级 PID", "Yaw 前馈"],
        ),
        (
            "card-stm32",
            "04 / FIRMWARE & OTA",
            "68 讲双轨 · 实板验证",
            "STM32 Bootloader IAP 与三通道 OTA",
            "独立实现 Flash 分区、VTOR/MSP 跳转与 UART/CAN/LoRa",
            "三通道分片升级，编写 68 讲寄存器/HAL 社团实训教材。",
            ["STM32F103", "REG + HAL", "Bootloader", "3 通道 OTA"],
        ),
        (
            "card-community",
            "05 / SIM & REAL CAR",
            "全国二等奖 · 省赛一等",
            "AIC 智慧社区巡检（实车 & 仿真）",
            "省赛 Gazebo 十点巡检获一等奖；国赛 MO-ASSEMBOTS-X",
            "实车落地红外热点、双视角去重与原图重放，76 项单测。",
            ["ROS Noetic", "红外 / 视觉", "离线重放", "19+57 单测"],
        ),
    ]

    for name, kicker, badge_txt, title_t, l1, l2, tags in cards:
        els = [
            f'<rect x="1" y="1" width="588" height="202" rx="14" fill="{P["surface"]}" stroke="{P["line"]}"/>',
            text(26, 36, kicker, 10.5, "muted", 600, MONO, 0.9),
            badge_right(564, 20, badge_txt),
            text(26, 74, title_t, 20.5, "ink", 700, SANS, -0.2),
            text(26, 106, l1, 13.5, "ink_soft", 400),
            text(26, 129, l2, 13.5, "muted", 400),
            line(26, 149, 564, 149, "line"),
        ]
        px = 26
        for t in tags:
            w, p_svg = pill(px, 163, t)
            els.append(p_svg)
            px += w + 7
        els.append(text(564, 179, "↗", 15, "accent", 600, MONO, anchor="end"))
        save(name, 590, 204, title_t, f"{l1}{l2}", [], els)

    # ── 4. Two Upstream Merged Open Source Cards (590 x 154) ───────────────────
    oss_cards = [
        (
            "card-nanopb",
            "MERGED · 2026.12.21",
            "nanopb/nanopb #1259 ↗",
            "Nanopb · 嵌入式 C 嵌套遍历状态修复",
            "修复 pb_walk() 失败后字段迭代器与栈帧未恢复问题，按入口深度退栈",
            "且不改公开结构体；预检 max_depth 并通过禁用动态内存/递归全量单测。",
        ),
        (
            "card-gazebo",
            "MERGED · 2026.11.06",
            "gazebosim/gz-sim #4162 ↗",
            "Gazebo Sim · CMake 对象库构建优化",
            "以 PIC OBJECT library 让 8 个系统插件与单测复用编译产物，补齐选项",
            "转发；通过 38 单测 / 43 集成，维护者实测 wall/CPU 耗时降 5%–7%。",
        ),
    ]
    for name, badge_txt, repo_txt, title_t, l1, l2 in oss_cards:
        els = [
            f'<rect x="1" y="1" width="588" height="152" rx="14" fill="{P["surface"]}" stroke="{P["line"]}"/>',
            f'<rect x="24" y="20" width="166" height="24" rx="12" fill="{P["emerald_soft"]}" stroke="{P["emerald_line"]}"/>',
            text(107, 36, badge_txt, 10.5, "emerald", 600, MONO, 0.3, anchor="middle"),
            text(564, 36, repo_txt, 12, "accent", 600, MONO, anchor="end"),
            text(24, 74, title_t, 18.5, "ink", 700, SANS, -0.2),
            text(24, 104, l1, 13, "ink_soft", 400),
            text(24, 126, l2, 13, "muted", 400),
        ]
        save(name, 590, 154, title_t, f"{l1}{l2}", [], els)

    # ── 5. Compact 3-Column Capabilities Strip (1200 x 168) ────────────────────
    stack_cols = [
        ("01 // EMBEDDED & OTA", "嵌入式底层与固件", "C / C++ · STM32F1/F4（寄存器 & HAL）· FreeRTOS", "CAN · UART/DMA · Bootloader IAP · UART/CAN/LoRa OTA"),
        ("02 // CONTROL & NAV", "整车电控与自主导航", "串级 PID · MIT 协议 · 四连杆 · 0.08 s 相位超前解耦", "ROS / ROS 2 · Mid-360 · Point-LIO · small_gicp · Nav2"),
        ("03 // BUILD & VERIFY", "构建、调试与回归体系", "Linux · Git · CMake / CTest · PlatformIO · ARM GCC", "DAP-Link · OpenOCD / GDB · VOFA+ · 离线仿真回归"),
    ]
    stack_els = [
        f'<rect x="1" y="1" width="1198" height="166" rx="14" fill="{P["surface"]}" stroke="{P["line"]}"/>'
    ]
    for i, (kicker, title_t, r1, r2) in enumerate(stack_cols):
        cx = 34 + i * 392
        if i > 0:
            stack_els.append(line(cx - 22, 26, cx - 22, 140, "line"))
        stack_els.extend([
            text(cx, 42, kicker, 10, "accent", 600, MONO, 0.9),
            text(cx, 72, title_t, 18, "ink", 700),
            text(cx, 108, r1, 12.8, "ink_soft", 500),
            text(cx, 134, r2, 12.2, "muted", 400),
        ])
    save("stack-strip", 1200, 168, "核心工程能力栈", "嵌入式底层与固件、整车电控与自主导航、构建调试与回归体系。", [], stack_els)

print("Generated Swiss Editorial light/dark SVG suite in assets/.")
