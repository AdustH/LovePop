# 💖 LovePop — 一个用 Tkinter 写的~~恐怖~~甜蜜弹窗表白小程序

> 💌 当地雷程序员开始表白，连窗口都会害羞地跳出来。

---

## 🌷 项目简介

**LovePop** 是一个基于 Python **Tkinter** 开发的趣味桌面小程序。  
运行后，它会在屏幕上不断随机弹出彩色小窗，  
每个小窗都显示一条~~温柔可爱的~~“表白提示语”。  
配合柔和恋爱系配色与爱心图标，让你的桌面瞬间变成~~恐怖~~甜蜜气泡世界🍓

---

## ✨ 功能特性

- 💞 **恋爱系配色**：内置 20 种柔和浪漫背景色，每次随机生成  
- 💖 **自定义图标与标题**：使用你自己的EXE图标（`loveico.ico`）与标题图标（`aixing.ico`）
- 🖥️ **多显示器支持**：弹窗仅在当前显示器范围内随机出现  
- 🎨 **Tkinter 原生实现**：不依赖任何第三方库  
- ⚙️ **可打包为 EXE**：完美兼容 PyInstaller  
- ⌨️ **快捷键退出**：一键关闭所有弹窗  

---

## 🧁 效果预览

> 考虑到电脑性能影响设置了弹窗窗口上限为300
>

https://github.com/user-attachments/assets/fc0d79a3-fa73-44ce-bcf6-be988080acbd


> 每个弹窗都拥有不同的颜色和甜蜜信息 💌  

---

## 🛠️ 使用方法

### 1️⃣ 克隆仓库
### 2️⃣ 运行程序
```bash
python love.py
```
确保你的目录中有：
```bash
love.py
aixing.ico
loveico.ico
```

---

## 🎁 打包为独立 EXE（Windows）

### 使用 PyInstaller
```bash
pyinstaller --onefile --windowed --clean --icon "loveico.ico" --add-data "aixing.ico;." love.py
```

---


## ⌨️ 快捷键说明
| 操作     | 快捷键              |
| ------ | ---------------- |
| 强制退出程序 | `Ctrl + Alt + Q` |
| 备用退出键  | `Ctrl + Alt + C` |

---

## 🎨 可爱恋爱风格配色（可自定义）
```bash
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
```
你可以自由替换成任何 Tkinter 支持的颜色名称或```#RGB```十六进制色。

---

## 💡 小贴士
 - 打包后若图标或位置异常，请确认 ```aixing.ico```以及```loveico.ico```已随可执行文件打包
 - 若多显示器环境下运行，弹窗只会在你启动 EXE 的那块显示器上出现
 - 如果想修改提示语或字体，可直接在 tips 列表中编辑

---

## 🌸 项目参考
  http://xhslink.com/o/2kp8bLrh83t 

---

## 🫡 致谢
 - 感谢小红书用户 **@友野 贺今林** 提供的可参考源码
 - 感谢我的 **ChatGPT** 帮我完成代码的自定义部分修改以及打包中遇到的问题修改

---

## 🌈 Star 一下支持作者吧！
如果你喜欢这个项目，别忘了点一个⭐️！
