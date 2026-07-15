# Screen Translator 截屏翻译工具

**Ctrl+Shift+T → 截屏选区 → OCR识别 → 自动翻译中文 → 悬浮窗展示**

## 使用方式

```bash
# 方式 1：双击运行
run.bat

# 方式 2：命令行
python main.py
```

> 如果快捷键不生效，请**以管理员身份运行**。

## 操作流程

1. 按 `Ctrl+Shift+T` 进入截屏模式（全屏遮罩）
2. 鼠标拖选要翻译的区域（看到蓝色虚线框）
3. 松开鼠标 → 自动 OCR 识别 → 自动翻译
4. 悬浮窗显示原文+译文，**点击任意位置关闭**
5. 按 `ESC` 取消截屏

## 文件结构

```
screen-translator/
├── main.py          # 入口：热键注册 + 流程串联
├── screenshot.py    # 全屏遮罩 + 鼠标拖选截图
├── ocr.py           # Tesseract OCR 离线识别
├── translator.py    # Google Translate 在线翻译
├── overlay.py       # 悬浮窗展示原文+译文
├── config.py        # 配置（热键、语言、样式）
├── requirements.txt
└── run.bat
```

## 配置

编辑 `config.py`：

- `HOTKEY` — 快捷键（默认 `ctrl+shift+t`）
- `TRANSLATE_TARGET` — 翻译目标语言（默认 `zh-CN`）
- `OCR_LANG` — OCR 识别语言（默认 `eng`）
- 窗口样式：透明度、颜色、字体大小等

## 依赖

- Python 3.10+
- Tesseract OCR 5.x（会自动检测 `C:\Program Files\Tesseract-OCR\tesseract.exe`）
- 见 `requirements.txt`
