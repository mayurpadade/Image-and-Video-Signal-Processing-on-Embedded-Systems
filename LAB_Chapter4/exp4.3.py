import matplotlib 
matplotlib . use ( " agg " )
import matplotlib . pyplot as plt
from PIL import Image
import numpy as np
from PIL . Image import Image as PILImage

def load_image_to_array(file_name: str) -> np.ndarray:
    try:
        img =np.array( Image.open( file_name ), dtype = np.uint8 )
    except OSError:
        print("Some exception occured")
    return img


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

def save_array_to_gray_image(np_array_img: np.ndarray, file_name:str) -> bool :
    assert isinstance(np_array_img,np.ndarray)
    assert isinstance(file_name, str)
    str_img_datatype = str ( np_array_img.dtype )
    if (str_img_datatype == "uint8" ):
        gray_img = np_array_img.convert("L")
        pil_gray = Image.fromarray(gray_img)
        return save_img(pil_gray, file_name, "png")
    else:
        return False
    

def convert_rgb_equal(img_rgb: np.ndarray) -> np.ndarray :
    #size = img_rgb.size
    height =  img_rgb.shape [0]
    width =  img_rgb.shape [1]

    red_ch = img_rgb.copy()
    green_ch = img_rgb.copy ()
    blue_ch = img_rgb.copy ()
    red_ch [: , : , 1:3] = 0
    green_ch [: , : , 0] = 0
    green_ch [: , : , 2] = 0
    blue_ch [: , : , :2] = 0

    gray_img = Image.new("L",(width, height))

    for x in range(width):
        for y in range(height):
            r = red_ch[x][y]
            g = green_ch[x][y]
            b = blue_ch[x][y]
            luminance  = (r + g +b)/3.0
            gray_img.putpixel((x,y),int(luminance))
    return gray_img

def convert_rgb_weighted_1(img_rgb: np.ndarray) -> np.ndarray :
    #size = img_rgb.size
    height =  img_rgb.shape [0]
    width =  img_rgb.shape [1]

    red_ch = img_rgb.copy()
    green_ch = img_rgb.copy ()
    blue_ch = img_rgb.copy ()
    red_ch [: , : , 1:3] = 0
    green_ch [: , : , 0] = 0
    green_ch [: , : , 2] = 0
    blue_ch [: , : , :2] = 0

    gray_img = Image.new("L",(width, height))

    for x in range(width):
        for y in range(height):
            r = red_ch[x][y]
            g = green_ch[x][y]
            b = blue_ch[x][y]
            luminance  = ((0.299 *r) + (0.587 *g) +(0.114*b))/3.0
            gray_img.putpixel((x,y),int(luminance))
    return gray_img

def convert_rgb_weighted_2(img_rgb: np.ndarray) -> np.ndarray:
    height =  img_rgb.shape [0]
    width =  img_rgb.shape [1]

    red_ch = img_rgb.copy()
    green_ch = img_rgb.copy ()
    blue_ch = img_rgb.copy ()
    red_ch [: , : , 1:3] = 0
    green_ch [: , : , 0] = 0
    green_ch [: , : , 2] = 0
    blue_ch [: , : , :2] = 0

    gray_img = Image.new("L",(width, height))
    



    






plt . subplot (2 , 3 , 1) (6)
plt . imshow ( mandrill_rgb )
plt . title ( " Mandrill RGB " )
plt . axis ( " off " )

plt . subplot (2 , 3 , 2)
plt . text (0 , 0.8 , " Image Size : " )
plt . text (0 , 0.6 , " Image Width : " )
plt . text (0 , 0.5 , " Image Height : " )
plt . text (0 , 0.3 , " Image Channels : " )
plt . text (0 , 0.2 , " Image Datatype : " )
plt . axis ( " off " )

plt . subplot (2 , 3 , 3)
plt . text (0 , 0.8 , str_img_size )
plt . text (0 , 0.6 , str_img_width )
plt . text (0 , 0.5 , str_img_height )
plt . text (0 , 0.3 , str_img_channels )
plt . text (0 , 0.2 , str_img_datatype )
plt . axis ( " off " )

plt . subplot (2 , 3 , 4)
plt . imshow ( mandrill_red_ch )
plt . title ( " Red Channel " )
plt . axis ( " off " )

plt . subplot (2 , 3 , 5)
plt . imshow ( mandrill_green_ch )
plt . title ( " Green Channel " )
plt . axis ( " off " )

plt . subplot (2 , 3 , 6)
plt . imshow ( mandrill_blue_ch )
plt . title ( " Blue Channel " )
plt . axis ( " off " )

plt . tight_layout ()