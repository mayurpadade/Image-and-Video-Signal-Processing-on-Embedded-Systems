from PIL import Image , ImageDraw 
from PIL . Image import Image as PILImage 
import os

BRIGHT_0 = "/imagebright0.png"
BRIGHT_1 = "/imagebright50.png"
BRIGHT_2 = "/imagebright100.png"
WIDTH = 160
HEIGHT = 120

def open_pic(file_path: str) -> PILImage:
    assert isinstance(file_path, str)
    try:
        pic = Image.open(file_path)
    except OSError:
        print("Exception")
        pass
    return pic
def convert_to_gray_1(img: PILImage) -> PILImage:
    gray_img = Image.new("L",(WIDTH, HEIGHT))
    for row in range(WIDTH):
        for col in range(HEIGHT):
            r,g,b = img.getpixel((row, col))
            luminance  = (r + g +b)/3.0
            gray_img.putpixel((row,col),int(luminance))
    return gray_img

def convert_to_gray_2(img: PILImage) -> PILImage:
    gray_img = Image.new("L",(WIDTH, HEIGHT))
    for row in range(WIDTH):
        for col in range(HEIGHT):
            r,g,b = img.getpixel((row, col))
            luminance  = ((0.299 *r) + (0.587 *g) +(0.114*b))/3.0
            gray_img.putpixel((row,col),int(luminance))
    return gray_img

def save_img ( pic : PILImage , pic_name : str , pic_type : str ) -> bool :
    assert isinstance ( pic , PILImage ) and isinstance ( pic_name , str ) and isinstance ( pic_type , str )
    file_name = pic_name #+ pic_type
    try :
        #with Image.open(pic) as im:
        pic.save(file_name, pic_type)
        result = True
    except OSError:
        result = False
    return result

img_path = "/home/pi/Lab/exp4/Imagebright50.png"
mandrill_img  = "/home/pi/Lab/exp4/mandrill.png"
#print(img_path)
# im1 = open_pic(img_path).copy()
# gray1 = convert_to_gray_1(im1)
# save_img(gray1, "gray1.png", "PNG")
# im2 = open_pic(img_path).copy()
# gray2 = convert_to_gray_2(im2)
# save_img(gray2, "gray2.png", "PNG")

im1 = open_pic(mandrill_img).copy()
gray1 = convert_to_gray_1(im1)
save_img(gray1, "gray1Mandrill.png", "PNG")
im2 = open_pic(mandrill_img).copy()
gray2 = convert_to_gray_2(im2)
save_img(gray2, "gray2Mandrill.png", "PNG")


def histogram(img_gray: PILImage) -> list[int]:
    for row in range(WIDTH):
        for col in range(HEIGHT):
            