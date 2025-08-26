# TMOI: Text Mosaic On Images

## 功能说明

本项目用于在图片上添加自定义文字马赛克：支持自定义文字内容、透明度、大小、旋转角度、颜色、字体及横纵间距。

## 环境配置

- python==3.11.10
- pillow==11.3.0
- 其它版本的python和pillow未经测试


## 使用方法

### 1. 配置参数

```python

# 配置参数示例
add_text_mosaic("input.jpg", # 输入文件路径
                text="Add your mosaic words here. 在此处添加马赛克文本。", # 要加入的马赛克文字 
                font_path="", # 字体文件路径，请自行查找并填写！！！
                font_size=80, # 字体大小
                color=(0,0,0), # RGB值
                alpha=70, # 透明度值，越大越不透明，越小越透明
                angle=45, # 文字逆时针旋转的角度
                x_spacing=1.1, y_spacing=3.1,   # x为横向间距，y为纵向间距
                output_path="output.jpg") # 输出文件路径
```
### 2. 运行代码

```python
python main.py
```

---

## License

本项目采用自定义非商业许可证，详见 [LICENSE](LICENSE) 文件。

