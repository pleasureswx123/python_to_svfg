import cv2
import numpy as np
import sys
import os

def png_to_svg(input_path):
    # 1. 检查文件是否存在
    if not os.path.exists(input_path):
        print(f"错误：找不到文件 '{input_path}'")
        return

    # 2. 读取图片 (保留 Alpha 通道)
    img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
    if img is None:
        print("错误：无法读取图片，请确保它是有效的图片文件。")
        return

    # 3. 提取 Alpha 通道作为掩模 (Mask)
    # 既然之前的脚本把背景变透明了，Alpha 通道就是最准确的轮廓来源
    if img.shape[2] == 4:
        alpha_channel = img[:, :, 3]
    else:
        # 如果不是透明图片，转为灰度并二值化
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, alpha_channel = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

    # 4. 寻找轮廓
    # RETR_TREE 会建立轮廓层级，方便处理像 'P' 或 'A' 这种中间有孔的字母
    contours, hierarchy = cv2.findContours(alpha_channel, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # 5. 开始构建 SVG 字符串
    height, width = alpha_channel.shape
    svg_header = f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg">'

    # 使用 fill-rule="evenodd" 可以完美处理字母中间的“孔”
    svg_path_data = f'<path fill="black" fill-rule="evenodd" d="'

    for cnt in contours:
        # 将轮廓坐标转换为 SVG 路径指令 (M = Move to, L = Line to, Z = Close path)
        points = cnt.reshape(-1, 2)
        if len(points) > 2:
            path_str = f"M {points[0][0]} {points[0][1]} "
            for i in range(1, len(points)):
                path_str += f"L {points[i][0]} {points[i][1]} "
            path_str += "Z "
            svg_path_data += path_str

    svg_path_data += '" />'
    svg_footer = "</svg>"

    # 6. 保存文件
    output_path = os.path.splitext(input_path)[0] + ".svg"
    with open(output_path, "w") as f:
        f.write(svg_header + svg_path_data + svg_footer)

    print(f"转换成功！矢量图已保存为: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python png_to_svg.py <图片文件名>")
    else:
        png_to_svg(sys.argv[1])