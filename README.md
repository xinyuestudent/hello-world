# 倒计时小工具（Windows 桌面）

这是一个用 **Python + Tkinter** 写的倒计时工具，可直接在 Windows 桌面运行。

## 功能

- 可新增多个倒计时，**最多 8 个**
- 每个倒计时可输入名称（例如：考试、生日、旅游）
- 每个倒计时可输入日期：年 / 月 / 日
- 每个倒计时支持开始 / 暂停 / 重置 / **删除**
- 支持多个倒计时**同时运行**
- 显示剩余：天 + 时:分:秒
- 最后 10 秒红色提醒
- 结束后弹窗提示并响铃
- 界面优化：卡片式布局 + 滚动列表（倒计时较多时更易管理）

## 运行方式

### 方式 1：直接用 Python 运行

```bash
python countdown_timer.py
```

### 方式 2：双击批处理（Windows）

双击项目里的 `run_timer.bat` 即可启动。

## 环境要求

- Windows
- Python 3.8+
- Tkinter（通常随 Python 自带）

## 打包成 exe（可选）

如果你想变成单文件可执行程序：

```bash
pip install pyinstaller
pyinstaller -F -w countdown_timer.py -n CountdownTimer
```

打包后在 `dist/CountdownTimer.exe`。
