import sys
import os
from PIL import Image

def convert_to_transparent_png(input_path, threshold=200):
    try:
        # 1. 检查文件是否存在
        if not os.path.exists(input_path):
            print(f"错误：找不到文件 '{input_path}'")
            return

        # 2. 自动生成输出文件名 (例如 input.png -> input_transparent.png)
        file_name, file_ext = os.path.splitext(input_path)
        output_path = f"{file_name}_transparent.png"

        # 3. 打开并处理图片
        img = Image.open(input_path).convert("RGBA")
        datas = img.getdata()

        new_data = []
        for item in datas:
            # 判断是否为白色背景
            if item[0] > threshold and item[1] > threshold and item[2] > threshold:
                new_data.append((255, 255, 255, 0)) # 透明
            else:
                new_data.append((0, 0, 0, 255))     # 纯黑不透明

        img.putdata(new_data)
        img.save(output_path, "PNG")
        print(f"处理成功！已保存为: {output_path}")

    except Exception as e:
        print(f"运行出错: {e}")

if __name__ == "__main__":
    # 检查用户是否输入了文件名
    if len(sys.argv) < 2:
        print("用法: python remove_bg.py <图片文件名>")
    else:
        # 获取命令行参数中的文件名
        input_file = sys.argv[1]
        convert_to_transparent_png(input_file)