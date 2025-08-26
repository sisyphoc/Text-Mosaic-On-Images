# TMOI: Text Mosaic On Images
# 在图片上添加自定义文字马赛克：支持自定义文字内容、透明度、大小、旋转角度、颜色、字体及横纵间距。
from PIL import Image, ImageDraw, ImageFont
import math
import os

def add_text_mosaic(
    image_path: str,
    text: str,
    font_path: str,
    font_size: int,
    color: tuple[int, int, int],
    alpha: int,
    angle: float,
    x_spacing: float,
    y_spacing: float,
    output_path: str
):

    # 校验参数
    if not image_path or not os.path.isfile(image_path):
        raise ValueError("错误：请指定有效的图片文件路径 (image_path)")
    if not text.strip():
        raise ValueError("错误：请填写要添加的文字 (text)")
    if not font_path or not os.path.isfile(font_path):
        raise ValueError("错误：请指定有效的字体文件路径 (font_path)")
    if font_size <= 0:
        raise ValueError("错误：字体大小 (font_size) 必须大于0")
    if not all(0 <= c <= 255 for c in color):
        raise ValueError("错误：颜色值 (color) 必须在0-255之间")
    if not 0 <= alpha <= 255:
        raise ValueError("错误：透明度 (alpha) 必须在0-255之间")
    if not isinstance(angle, (int, float)):
        raise ValueError("错误：旋转角度 (angle) 必须为数字")
    if x_spacing <= 0 or y_spacing <= 0:
        raise ValueError("错误：横向与纵向间距 (x_spacing/y_spacing) 必须大于0")
    if not output_path.strip():
        raise ValueError("错误：请指定输出图片路径 (output_path)")

    # 1. 打开原图
    image = Image.open(image_path).convert("RGBA")
    W, H = image.size

    # 2. 计算需要的画布大小（保证旋转后不留空）
    diag = int(math.sqrt(W*W + H*H))  # 对角线长度
    canvas_size = (diag, diag)

    # 3. 创建透明画布
    overlay = Image.new("RGBA", canvas_size, (255,255,255,0))
    draw = ImageDraw.Draw(overlay)
    font = ImageFont.truetype(font_path, font_size)

    # 4. 计算文字大小
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    # 5. 分别控制横向、纵向的间距
    step_x = int(text_w * x_spacing)
    step_y = int(text_h * y_spacing)

    # 6. 铺满画布
    for y in range(0, diag, step_y):
        for x in range(0, diag, step_x):
            draw.text((x, y), text, font=font, fill=(color[0], color[1], color[2], alpha))

    # 7. 旋转
    rotated = overlay.rotate(angle, expand=True)

    # 8. 裁剪回原图大小，居中
    w2, h2 = rotated.size
    left = (w2 - W) // 2
    top = (h2 - H) // 2
    rotated_cropped = rotated.crop((left, top, left + W, top + H))

    # 9. 合成
    result = Image.alpha_composite(image, rotated_cropped)

    # 10. 保存
    result.convert("RGB").save(output_path)


# 示例主程序
add_text_mosaic("input.jpg", # 输入文件路径
                text="Add your mosaic words here. 在此处添加马赛克文本。", # 要加入的马赛克文字 
                font_path="", # 字体文件路径，请自行查找并填写！！！
                font_size=80, # 字体大小
                color=(0,0,0), # RGB值
                alpha=70, # 透明度值，越大越不透明，越小越透明
                angle=45, # 文字逆时针旋转的角度
                x_spacing=1.1, y_spacing=3.1,   # x为横向间距，y为纵向间距
                output_path="output.jpg") # 输出文件路径


