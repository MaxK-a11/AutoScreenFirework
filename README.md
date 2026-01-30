# 🎆 烟花动画定时器

> 一个简洁美观的 Windows 桌面小工具，定时在屏幕底部播放烟花动画，为您的工作增添一丝乐趣。

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

## ✨ 功能特点

- ⏰ **定时播放**：可设置 1-120 分钟间隔，自动播放烟花动画
- 🎨 **自定义颜色**：支持多种预设颜色方案（经典、暖色、冷色、彩虹）
- 📍 **底部显示**：动画窗口固定在屏幕底部居中，不干扰工作
- 🖱️ **点击关闭**：点击动画窗口可提前结束
- 🔔 **倒计时提醒**：实时显示下次播放剩余时间

## 📸 预览

[这里可以添加软件截图]

## 🚀 快速开始

### 环境要求
- Windows 10 或 Windows 11
- Python 3.7 或更高版本（安装时勾选 "Add Python to PATH"）

### 运行方式

**方式1：双击运行（推荐）**
```
双击 start.bat
```

**方式2：命令行运行**
```bash
python firework.py
```

## 📝 使用说明

1. **设置间隔**：选择或输入播放间隔（1-120分钟）
2. **选择颜色**：点击预设按钮或添加自定义颜色
3. **开始运行**：点击"开始"按钮启动定时器
4. **立即测试**：点击"测试"按钮预览效果

## 🛠️ 开机自启动（可选）

如需开机自启动，可手动设置：

**方法1：创建快捷方式到启动文件夹**
1. 在 `firework.py` 上右键 → 发送到 → 桌面快捷方式
2. 按 `Win + R`，输入 `shell:startup`，回车
3. 将桌面快捷方式复制到打开的文件夹中

**方法2：使用任务计划程序**
1. 搜索并打开"任务计划程序"
2. 创建基本任务 → 触发器选择"当我登录时"
3. 操作选择"启动程序"，选择 `pythonw.exe` 和 `firework.py`

## 📁 文件说明

| 文件 | 说明 |
|------|------|
| `firework.py` | 主程序（核心文件） |
| `start.bat` | Windows 启动脚本 |
| `requirements.txt` | 依赖说明（无需额外安装） |
| `README.md` | 项目说明 |
| `.gitignore` | Git 忽略规则 |

## 💻 技术说明

- 使用 Python 内置库 `tkinter` 开发，**无需安装任何依赖**
- 烟花动画使用 tkinter Canvas 绘制
- 窗口位置精确计算，始终固定在屏幕底部

## 🐛 常见问题

**Q: 运行时报错 "Python not found"？**  
A: 请安装 [Python 3.7+](https://www.python.org/downloads/)，安装时**务必勾选** "Add Python to PATH"

**Q: 运行时闪退？**  
A: 请使用命令行 `python firework.py` 运行，查看具体错误信息

**Q: 如何修改烟花效果？**  
A: 编辑 `firework.py`，可调整：
- `FireworkParticle.size` - 粒子大小
- `FireworkAnimation.height` - 窗口高度
- `FireworkAnimation.width` - 窗口宽度

## 📜 开源协议

MIT License - 可自由使用和修改

---

**祝您使用愉快！** 🎉
