"""Generate minimalist Swiss-Tech light/dark SVG artwork for github.com/czself.

All SVGs are self-contained with zero external dependencies and automatically adapt
to GitHub light and dark themes via <picture> media queries in README.md.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"


def text(x, y, value, size=18, fill="fg", weight=400, font=SANS, spacing=None, anchor=None):
    attrs = [
        f'x="{x}"',
        f'y="{y}"',
        f'fill="{palette[fill]}"',
        f'font-family="{font}"',
        f'font-size="{size}"',
        f'font-weight="{weight}"',
    ]
    if spacing is not None:
        attrs.append(f'letter-spacing="{spacing}"')
    if anchor is not None:
        attrs.append(f'text-anchor="{anchor}"')
    return f'<text {" ".join(attrs)}>{escape(value)}</text>'


def line(x1, y1, x2, y2, color="line", width=1, dash=None):
    d = f"M{x1} {y1}H{x2}" if y1 == y2 else (f"M{x1} {y1}V{y2}" if x1 == x2 else f"M{x1} {y1}L{x2} {y2}")
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" stroke="{palette[color]}" stroke-width="{width}"{extra}/>'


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


def card_icon(kind, x, y):
    paths = {
        "robot": (
            '<rect x="5" y="7" width="18" height="14" rx="4"/>'
            '<path d="M14 2v5M2 14h3M23 14h3M9.5 14h.01M18.5 14h.01M10 18h8"/>'
        ),
        "pr": (
            '<circle cx="7" cy="7" r="3"/><circle cx="7" cy="21" r="3"/><circle cx="21" cy="21" r="3"/>'
            '<path d="M7 10v8M13 7h4a4 4 0 0 1 4 4v7"/><path d="M16 4l-3 3 3 3"/>'
        ),
        "chip": (
            '<rect x="7" y="7" width="14" height="14" rx="2.5"/>'
            '<path d="M10 2v5M18 2v5M10 21v5M18 21v5M2 10h5M2 18h5M21 10h5M21 18h5"/>'
            '<path d="M11 14h6"/>'
        ),
        "nav": (
            '<path d="M4 22L12 14l6 4 6-13"/><path d="M19 5h5v5"/>'
            '<circle cx="4" cy="22" r="2.2"/><circle cx="12" cy="14" r="2"/><circle cx="18" cy="18" r="2"/>'
        ),
    }
    return (
        f'<g transform="translate({x} {y})" fill="none" stroke="{palette["accent"]}" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{paths[kind]}</g>'
    )


def pill(x, y, label, bg="pill_bg", stroke="line", fg="muted"):
    units = sum(1.65 if ord(ch) > 127 else 1.0 for ch in label)
    w = max(60, int(units * 7.8 + 24))
    return w, (
        f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="6" fill="{palette[bg]}" stroke="{palette[stroke]}"/>'
        + text(x + w / 2, y + 16, label, 11, fg, 500, MONO, anchor="middle")
    )


for dark in (False, True):
    suffix = "-dark" if dark else ""
    palette = (
        {
            "bg": "#080c14",
            "panel": "#0d1320",
            "inset": "#090e18",
            "fg": "#f4f7fb",
            "fg_soft": "#cbd5e1",
            "muted": "#8b9ab0",
            "line": "#1e2a3d",
            "line_strong": "#2d3f5a",
            "accent": "#38bdf8",
            "accent2": "#818cf8",
            "green": "#34d399",
            "green_bg": "#0b2420",
            "green_line": "#164e42",
            "pill_bg": "#111927",
            "dot": "#1e2d44",
        }
        if dark
        else {
            "bg": "#ffffff",
            "panel": "#f8fafc",
            "inset": "#ffffff",
            "fg": "#0f172a",
            "fg_soft": "#334155",
            "muted": "#64748b",
            "line": "#e2e8f0",
            "line_strong": "#cbd5e1",
            "accent": "#0284c7",
            "accent2": "#4f46e5",
            "green": "#059669",
            "green_bg": "#ecfdf5",
            "green_line": "#a7f3d0",
            "pill_bg": "#f1f5f9",
            "dot": "#cbd5e1",
        }
    )

    # 1. Hero Banner (1200 x 380)
    hero_defs = [
        f'<pattern id="dots{suffix}" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{palette["dot"]}" opacity="{0.55 if dark else 0.45}"/></pattern>',
        f'<radialGradient id="glow{suffix}" cx="78%" cy="18%" r="52%">'
        f'<stop offset="0%" stop-color="{palette["accent"]}" stop-opacity="{0.18 if dark else 0.11}"/>'
        f'<stop offset="55%" stop-color="{palette["accent2"]}" stop-opacity="{0.07 if dark else 0.04}"/>'
        f'<stop offset="100%" stop-color="{palette["bg"]}" stop-opacity="0"/></radialGradient>',
        f'<linearGradient id="accentBar{suffix}" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{palette["accent"]}"/>'
        f'<stop offset="100%" stop-color="{palette["accent2"]}"/></linearGradient>',
    ]
    hero = [
        f'<rect x="1" y="1" width="1198" height="378" rx="18" fill="{palette["panel"]}" stroke="{palette["line"]}"/>',
        f'<rect x="1" y="1" width="1198" height="378" rx="18" fill="url(#dots{suffix})"/>',
        f'<rect x="1" y="1" width="1198" height="378" rx="18" fill="url(#glow{suffix})"/>',
        f'<rect x="44" y="34" width="372" height="28" rx="14" fill="{palette["green_bg"]}" stroke="{palette["green_line"]}"/>',
        f'<circle cx="62" cy="48" r="4" fill="{palette["green"]}"/>',
        text(76, 52, "OPEN TO INTERNSHIP · EMBEDDED & ROBOTICS", 11.5, "green", 600, MONO, 0.6),
        text(44, 134, "施震", 64, "fg", 700, SANS, -1),
        text(184, 132, "/ czself", 28, "muted", 400, MONO, -0.5),
        f'<rect x="44" y="152" width="52" height="3" rx="1.5" fill="url(#accentBar{suffix})"/>',
        text(44, 192, "从 STM32 底层固件，到整车实时控制与自主导航。", 22, "fg_soft", 500),
        text(44, 224, "豫章师范学院 · 软件工程（2029届）· 机器人社团创始人 · 68 讲 STM32 双轨课程作者", 14.5, "muted", 400),
        # Right side mini architecture layers card
        f'<rect x="748" y="34" width="408" height="206" rx="12" fill="{palette["inset"]}" stroke="{palette["line_strong"]}"/>',
        text(768, 59, "FULL-STACK ARCHITECTURE", 10.5, "accent", 600, MONO, 1.1),
        text(1136, 59, "VERIFIED", 10, "green", 600, MONO, 0.8, anchor="end"),
        line(748, 72, 1156, 72, "line"),
    ]
    layers = [
        ("L4 · AUTONOMY", "Mid-360 · Point-LIO · 边转边导航 · 红外视觉"),
        ("L3 · LINK", "UART / DMA · CRC16 · 原图位姿异步留存"),
        ("L2 · CONTROL", "STM32F407 · FreeRTOS · CAN 9 路电机"),
        ("L1 · FIRMWARE", "寄存器/HAL 双轨 · Bootloader · 3 通道 OTA"),
    ]
    for i, (tag, desc_txt) in enumerate(layers):
        ly = 84 + i * 37
        hero.extend([
            f'<rect x="764" y="{ly}" width="376" height="30" rx="6" fill="{palette["panel"]}" stroke="{palette["line"]}"/>',
            f'<rect x="764" y="{ly + 5}" width="2.5" height="20" rx="1" fill="{palette["accent"]}"/>',
            text(776, ly + 19, tag, 10, "accent", 600, MONO, 0.5),
            text(886, ly + 19, desc_txt, 11.5, "fg_soft", 500),
        ])

    # Bottom 4 metrics bar
    hero.append(line(44, 266, 1156, 266, "line"))
    metrics = [
        ("RM2027 · REAL ROBOT", "5–6 cm · 3.4 rad/s", "15.9 kg 实车 3D 首锁与边转边导航"),
        ("ROBOMASTER & AIC", "全国 16 强 · 国二", "RM 1v1/3v3 + 智慧社区全国二等"),
        ("OPEN SOURCE", "Gazebo PR #4162", "上游 main 已合并 · 提速 5%–7%"),
        ("FIRMWARE & OTA", "68 讲 STM32 双轨", "Bootloader IAP · 三通道 OTA"),
    ]
    for idx, (eyebrow, big, sub) in enumerate(metrics):
        mx = 44 + idx * 284
        if idx > 0:
            hero.append(line(mx - 22, 286, mx - 22, 354, "line"))
        hero.extend([
            text(mx, 296, eyebrow, 10.5, "muted", 600, MONO, 1.0),
            text(mx, 326, big, 21, "fg", 700),
            text(mx, 350, sub, 13, "muted", 400),
        ])

    save(
        "profile-hero",
        1200,
        380,
        "施震 (czself) · 嵌入式与机器人电控",
        "RM2027 哨兵实车 3D 定位与边转边导航、RM2026 步兵 9 路电机电控（全国16/32强）、Gazebo Sim PR #4162 上游合并、智慧社区全国二等奖与 68 讲 STM32 双轨课程。",
        hero_defs,
        hero,
    )

    # 2. Four Flagship Project Cards (590 x 216 each -> crisp 2x2 grid)
    project_cards = [
        (
            "card-rm",
            "robot",
            "01 / ROBOMASTER · REAL ROBOT 3D SPIN-NAV",
            "RM2027 哨兵实车 & RM2026 步兵",
            "15.9 kg 倒装 Mid-360 实机定位（5–6 cm 首锁 / 3.1 cm Z 抖动），",
            "0.08 s 相位超前边转边导航 + RM2026 9 路电控（全国16/32强）。",
            ["ROS 2 Humble", "Mid-360", "Spin-Nav", "STM32F407"],
        ),
        (
            "card-gazebo",
            "pr",
            "02 / UPSTREAM OPEN SOURCE · MERGED",
            "Gazebo Sim · PR #4162 构建优化",
            "引入 CMake PIC OBJECT library 复用 8 个系统编译产物，",
            "38 单测 / 43 集成通过，维护者实测构建耗时降 5%–7%。",
            ["C++", "CMake", "PIC Object Lib", "Merged"],
        ),
        (
            "card-stm32",
            "chip",
            "03 / FIRMWARE & BOOTLOADER · 68 LESSONS",
            "STM32 寄存器/HAL 双轨课程 & OTA",
            "独立编写并实操验证 68 讲社团培训课程，覆盖外设、",
            "FreeRTOS、Bootloader IAP（VTOR/MSP）与三通道 OTA。",
            ["STM32F103", "REG + HAL", "Bootloader", "UART/CAN/LoRa"],
        ),
        (
            "card-community",
            "nav",
            "04 / NATIONAL 2ND · PROVINCIAL 1ST · 76 TESTS",
            "智慧社区巡检（国赛实车 & 省赛仿真）",
            "AIC 智慧社区全国二等奖 / 省赛一等奖；MO-ASSEMBOTS-X 实车",
            "站点调度、红外热点、双视角去重与原图位姿回放，19+57 单测。",
            ["ROS Noetic", "全国二等奖", "红外/视觉", "19+57 Tests"],
        ),
    ]

    for name, kind, eyebrow, title, line1, line2, tags in project_cards:
        cdefs = [
            f'<linearGradient id="top_{name}{suffix}" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0%" stop-color="{palette["accent"]}" stop-opacity="0.85"/>'
            f'<stop offset="100%" stop-color="{palette["accent2"]}" stop-opacity="0.2"/></linearGradient>'
        ]
        els = [
            f'<rect x="1" y="1" width="588" height="214" rx="14" fill="{palette["panel"]}" stroke="{palette["line"]}"/>',
            f'<rect x="24" y="1" width="140" height="2.5" rx="1" fill="url(#top_{name}{suffix})"/>',
            text(26, 36, eyebrow, 10.5, "accent", 600, MONO, 0.9),
            card_icon(kind, 536, 22),
            text(26, 74, title, 22, "fg", 700),
            text(26, 108, line1, 14, "fg_soft", 400),
            text(26, 132, line2, 14, "muted", 400),
            line(26, 156, 564, 156, "line"),
        ]
        px = 26
        for t in tags:
            w, p_svg = pill(px, 172, t)
            els.append(p_svg)
            px += w + 8
        els.append(text(564, 188, "↗", 15, "accent", 600, MONO, anchor="end"))
        save(name, 590, 216, title, f"{line1}{line2}", cdefs, els)

    # 3. Compact 3-Column Tech Stack Strip (1200 x 190)
    stack_cols = [
        ("01 // EMBEDDED & RTOS", "嵌入式底层与固件", "C / C++ · STM32F1/F4（寄存器 & HAL）· FreeRTOS", "CAN · UART/DMA · SPI/I²C · Bootloader IAP · 三通道 OTA"),
        ("02 // CONTROL & ROBOTICS", "整车电控与机器人软件", "串级 PID · Yaw 前馈 · 0.08 s 相位超前小陀螺解耦", "ROS / ROS 2 · Mid-360 · Point-LIO · small_gicp · Nav2"),
        ("03 // BUILD & VERIFICATION", "构建、调试与验证体系", "Linux · Git · CMake / Ninja · PlatformIO · Docker", "DAP-Link · OpenOCD / GDB · VOFA+ · 主机与离线回归测试"),
    ]
    stack_els = [
        f'<rect x="1" y="1" width="1198" height="188" rx="14" fill="{palette["panel"]}" stroke="{palette["line"]}"/>'
    ]
    for i, (kicker, title, row1, row2) in enumerate(stack_cols):
        cx = 34 + i * 392
        if i > 0:
            stack_els.append(line(cx - 22, 26, cx - 22, 162, "line"))
        stack_els.extend([
            text(cx, 44, kicker, 10.5, "accent", 600, MONO, 0.9),
            text(cx, 76, title, 19, "fg", 700),
            text(cx, 114, row1, 13, "fg_soft", 500),
            text(cx, 142, row2, 12.5, "muted", 400),
        ])
    save("stack-strip", 1200, 190, "技术栈总览", "嵌入式底层、整车电控与机器人软件、构建调试与验证体系。", [], stack_els)

print("Generated minimalist Swiss-Tech light/dark SVG suite in assets/.")
