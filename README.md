# Python 图片处理工具集

一组用于图片处理的 Python 脚本，支持去除白色背景并转换为透明 PNG，以及将 PNG 转换为 SVG 矢量图。

## 脚本说明

### 1. `remove_bg.py` — 去除白色背景

将图片中的白色背景替换为透明，输出带透明通道的 PNG 文件。

**依赖：**
```bash
pip install Pillow
```

**用法：**
```bash
python remove_bg.py <图片文件名>
```

**示例：**
```bash
python remove_bg.py logo.png
# 输出：logo_transparent.png
```

**参数说明：**
- `input_path`：输入图片路径
- `threshold`（可选，默认 200）：判断白色背景的亮度阈值，值越小去背景越激进

---

### 2. `png_to_svg.py` — PNG 转 SVG 矢量图

读取带透明通道的 PNG 图片，提取轮廓并生成对应的 SVG 矢量文件。

**依赖：**
```bash
pip install opencv-python numpy
```

**用法：**
```bash
python png_to_svg.py <图片文件名>
```

**示例：**
```bash
# 推荐先用 remove_bg.py 去除背景，再转换为 SVG
python remove_bg.py logo.png
python png_to_svg.py logo_transparent.png
# 输出：logo_transparent.svg
```

---

## 推荐工作流

```
原始 PNG (白色背景)
       ↓
  remove_bg.py
       ↓
透明背景 PNG (_transparent.png)
       ↓
  png_to_svg.py
       ↓
    SVG 矢量图
```

## 环境要求

- Python 3.7+

**一键安装所有依赖：**
```bash
pip install -r requirements.txt
```
