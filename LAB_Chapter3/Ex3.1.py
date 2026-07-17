# Exercise 3.1
from PIL import Image , ImageDraw 
from PIL . Image import Image as PILImage 
import time 

# Global variables
BLACK = 0 
WHITE = 1
CHESS_SIZE = [8 , 8]
FIELD_SIZE = [10 , 20]
WIDTH = CHESS_SIZE [0] * FIELD_SIZE [0]             #40 pixels
HEIGHT = CHESS_SIZE [1] * FIELD_SIZE [1]            #40 pixels

# Exercise 3.2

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


def create_blank_img ( pic_width : int , pic_height : int ) -> PILImage :
    assert isinstance ( pic_width , int ) and isinstance ( pic_height , int )
    assert ( pic_width > 0) and ( pic_height > 0)
    pic = Image.new("1", (pic_width, pic_height), 255)
    return pic


# Exercise 3.3


def create_chessboard_1() -> PILImage :
    start = time.time()
    bw = [ WHITE , BLACK ] 
    chess_field = create_blank_img (WIDTH, HEIGHT)
    for i in range ( WIDTH ) :
        cell_i = i//5 + 1
        #print("cell_i" +str(cell_i))
        for j in range ( HEIGHT ) :
            cell_j = j//5 +1
            #print("cell_j" + str(cell_j))
            #print(cell_i + cell_j)
            if ((cell_i + cell_j) % 2 == 0):
                chess_field.putpixel((i,j), bw[1])
            else:
                chess_field.putpixel((i,j), bw[0])
    stop = time.time()
    print("Chessboard 1 : "+ str(stop-start))
    return chess_field


img = create_chessboard_1()
#save_img(img, "chessboard.pbm", "PPM")

#Excercise 3.5

def open_pic(file_path: str) -> PILImage:
    assert isinstance(file_path, str)
    try:
        pic = Image.open(file_path)
    except OSError:
        pass
    return pic

def create_black_frame(pic: PILImage, frame_width: int) -> PILImage :
    new_width = WIDTH + 2*frame_width
    new_height = HEIGHT + 2*frame_width
    pic_with_frame = create_blank_img(new_width, new_height)
    Image.Image.paste(pic_with_frame, pic , (frame_width, frame_width))   
    return pic_with_frame

frame = create_black_frame(img, 5)
#save_img(frame, "frame1.pbm", "PPM")

def transpose_pic(pic: PILImage) -> PILImage :
    transpose_img = create_blank_img(HEIGHT, WIDTH)
    for i in range ( WIDTH ) :
        for j in range ( HEIGHT ) :
            transpose_img.putpixel((j,i), pic.getpixel((i,j)))
    return transpose_img

transpose = transpose_pic(img)
#save_img(transpose, "transpose3.pbm", "PPM")

 #Excercise 3.6

def create_bbox(position: tuple[int, int]) -> tuple[int, int, int, int] :
    x0, y0 = position
    x1 = x0 + FIELD_SIZE[0]
    y1 = y0 + FIELD_SIZE[1]

    x1 = min(x1, WIDTH)
    y1 = min(y1, HEIGHT)

    bbox = (x0, y0, x1, y1)
    #print(bbox)

    return bbox

def create_chessboard_2() -> PILImage:
    start = time.time()
    chessboard = Image.new("1", (WIDTH, HEIGHT), 255)
    for row in range(CHESS_SIZE[0]):
        for col in range(CHESS_SIZE[1]):
            if ((row + col) % 2 ==0) :
                pos = row * FIELD_SIZE[0], col * FIELD_SIZE[1]
                current_box = create_bbox(pos)
                chessboard.paste(0,current_box)
    stop = time.time()
    print("Chessboard 2 : "+ str(stop-start))
    return chessboard

chess_patch = create_chessboard_2()
#save_img(chess_patch, "chesspatch1.pbm", "PPM")

#Excercise 3.7
def create_chessboard_3() -> PILImage:
    start = time.time()
    #bw = [ WHITE , BLACK ] 
    chess_field = create_blank_img (WIDTH, HEIGHT)
    draw = ImageDraw.Draw(chess_field)
    for i in range ( WIDTH ) :
        cell_i = i//5 + 1
        #print("cell_i" +str(cell_i))
        for j in range ( HEIGHT ) :
            cell_j = j//5 +1
            if ((cell_i + cell_j) % 2 == 0):
                draw.point((i,j), 0)
                #chess_field.putpixel((i,j), bw[1])

    del draw
    stop = time.time()
    print("Chessboard 3 : "+ str(stop-start))
    return chess_field

chess_draw = create_chessboard_3()
save_img(chess_draw, "chess80_160.pbm", "PPM")


