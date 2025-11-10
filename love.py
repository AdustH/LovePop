import tkinter as tk
import random
import sys
import os
import ctypes
from ctypes import wintypes

# ===================== DPI 与资源路径 =====================

def _set_dpi_awareness():
    """启用 DPI 感知，避免高 DPI/多显示器取到错误尺寸"""
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)  # per-monitor-DPI
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass

def resource_path(relative_path: str) -> str:
    """兼容 PyInstaller 单文件打包后的资源路径"""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

# ===================== 只在“当前显示器”上弹窗 =====================

# WinAPI 常量与结构体
MONITOR_DEFAULTTONEAREST = 2

class POINT(ctypes.Structure):
    _fields_ = [("x", wintypes.LONG), ("y", wintypes.LONG)]

class RECT(ctypes.Structure):
    _fields_ = [("left",   wintypes.LONG),
                ("top",    wintypes.LONG),
                ("right",  wintypes.LONG),
                ("bottom", wintypes.LONG)]

class MONITORINFO(ctypes.Structure):
    _fields_ = [("cbSize",  wintypes.DWORD),
                ("rcMonitor", RECT),
                ("rcWork",    RECT),
                ("dwFlags",   wintypes.DWORD)]

user32 = ctypes.windll.user32

def get_current_monitor_workarea():
    """
    返回启动时“鼠标所在显示器”的工作区 (mx, my, mw, mh)
    工作区 = 屏幕区域去掉任务栏，更贴近用户可见范围
    失败则兜底为主屏大小
    """
    try:
        pt = POINT()
        user32.GetCursorPos(ctypes.byref(pt))  # 启动瞬间鼠标所在坐标
        hmon = user32.MonitorFromPoint(pt, MONITOR_DEFAULTTONEAREST)

        mi = MONITORINFO()
        mi.cbSize = ctypes.sizeof(MONITORINFO)
        if user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
            # 用 rcWork（排除任务栏），也可换 rcMonitor（含任务栏）
            left, top = mi.rcWork.left, mi.rcWork.top
            right, bottom = mi.rcWork.right, mi.rcWork.bottom
            return left, top, right - left, bottom - top
    except Exception:
        pass

    # 兜底：主屏
    sw = user32.GetSystemMetrics(0)   # SM_CXSCREEN
    sh = user32.GetSystemMetrics(1)   # SM_CYSCREEN
    return 0, 0, sw, sh

# ===================== 全局配置 =====================

exit_flag = False
all_windows = []
MAX_WINDOWS = 400
CREATE_INTERVAL = 100  # ms

ICO_PATH = resource_path("aixing.ico")  #弹窗的图标
TITLE_TEXT = "爱你"   # 弹窗的标题

# 本次运行使用的目标显示器工作区（启动时锁定一次）
MON_LEFT = 0
MON_TOP  = 0
MON_W    = 0
MON_H    = 0

def set_window_appearance(win: tk.Toplevel):
    """统一设置窗口图标与标题"""
    try:
        win.iconbitmap(ICO_PATH)
    except Exception as e:
        print(f"设置图标失败：{e}")
    win.title(TITLE_TEXT)

# ===================== 主逻辑 =====================

def show_warn_tip():
    """创建单个小提示窗口（仅在当前显示器随机）"""
    if exit_flag:
        return

    try:
        window = tk.Toplevel()
        all_windows.append(window)

        # 先隐藏并刷新，避免初始化早期获取到错误尺寸
        window.withdraw()
        window.update_idletasks()

        # 在“当前显示器工作区”内随机
        win_w, win_h = 250, 60
        max_x = max(0, MON_W - win_w)
        max_y = max(0, MON_H - win_h)

        x = MON_LEFT + (0 if max_x == 0 else random.randint(0, max_x))
        y = MON_TOP  + (0 if max_y == 0 else random.randint(0, max_y))

        # 应用外观与位置
        set_window_appearance(window)
        window.geometry(f"{win_w}x{win_h}+{x}+{y}")
        window.deiconify()
        # 稍后再置顶，避免首次显示被系统“礼貌调整”
        window.after(1, lambda: window.attributes('-topmost', True))

        tips = [
            "想你想你想你", "别刷小红书了", "爱你爱你爱你", "为什么不给我发消息",
            "你在干什么", "你要爱我"
        ]
        bg_colors = [
                        "mistyrose",      # 玫瑰雾粉
                        "lightpink",      # 浅粉
                        "pink",           # 甜粉
                        "hotpink",        # 热情粉
                        "plum",           # 李子紫
                        "lavender",       # 薰衣草紫
                        "thistle",        # 蓟花紫
                        "peachpuff",      # 桃子色
                        "lightgoldenrodyellow",  # 柔黄
                        "papayawhip",     # 木瓜奶油
                        "seashell",       # 贝壳白
                        "honeydew",       # 蜜露绿
                        "mintcream",      # 薄荷奶
                        "aliceblue",      # 淡蓝
                        "lightcyan",      # 浅青
                        "lemonchiffon",   # 柠檬奶油
                        "oldlace",        # 旧花边
                        "linen",          # 亚麻白
                        "lavenderblush",  # 腮红粉
                        "cornsilk"        # 玉米丝黄
]

        tk.Label(
            window,
            text=random.choice(tips),
            bg=random.choice(bg_colors),
            font=("微软雅黑", 16),
            width=30,
            height=3
        ).pack()

        # 快捷键
        for seq in ('<Control-Alt-q>', '<Control-Alt-Q>', '<Control-c>', '<Control-C>'):
            window.bind(seq, lambda e: force_exit())

        # 定时检查退出
        def check_exit():
            if exit_flag:
                try:
                    window.destroy()
                except:
                    pass
            else:
                window.after(50, check_exit)
        check_exit()

    except Exception as e:
        print(f"创建窗口时出错: {e}")

def create_windows_periodically():
    """持续按间隔创建窗口"""
    if exit_flag or len(all_windows) > MAX_WINDOWS:
        return
    show_warn_tip()
    root.after(CREATE_INTERVAL, create_windows_periodically)

def force_exit():
    """强制退出程序"""
    global exit_flag
    if exit_flag:
        return
    print("正在退出程序...")
    exit_flag = True

    # 关闭所有子窗口
    for win in all_windows:
        try:
            win.destroy()
        except:
            pass

    # 关闭主窗口
    try:
        root.quit()
        root.destroy()
    except:
        pass

    os._exit(0)

# ===================== 程序入口 =====================

if __name__ == "__main__":
    _set_dpi_awareness()  # 关键：先声明 DPI 感知

    # 锁定“本次运行的目标显示器工作区”（鼠标所在显示器）
    l, t, w, h = get_current_monitor_workarea()
    MON_LEFT, MON_TOP, MON_W, MON_H = l, t, w, h
    # print(MON_LEFT, MON_TOP, MON_W, MON_H)  # 调试可打开

    root = tk.Tk()
    root.withdraw()       # 隐藏主窗口（如需显示可注释掉）
    set_window_appearance(root)

    # 退出快捷键
    for seq in ('<Control-Alt-q>', '<Control-Alt-Q>', '<Control-c>', '<Control-C>'):
        root.bind(seq, lambda e: force_exit())

    # 备用：按钮退出方式（主窗若显示）
    exit_btn = tk.Button(
        root,
        text="强制退出程序 (Ctrl+Alt+Q)",
        command=force_exit,
        bg="red",
        fg="white",
        font=("微软雅黑", 10)
    )
    exit_btn.pack(pady=10)
    # root.deiconify()  # 若想显示主窗口请取消注释

    # 启动循环创建小窗口
    create_windows_periodically()

    try:
        root.mainloop()
    except Exception as e:
        print(f"程序异常: {e}")
        force_exit()
#pyinstaller --onefile --windowed --clean --icon "loveico.ico" --add-data "aixing.ico;." love.py
