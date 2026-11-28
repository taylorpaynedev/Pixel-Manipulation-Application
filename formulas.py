from matplotlib import image
import numpy as np
from PIL import Image
from pyparsing import White
from loaders import load_image, display_image, save_image
from geometry import getMiddlePoint, rotate_image, flip_horizontal, flip_vertical, get_image_dimensions, resize_image, get_image_histogram
from operations import horizontal_lines_non_transparent, lines_horizontal, lines_vertical, dots, gif_to_frames, toBinaryImage, overlay_image, replaceBlackWithTransparency, replaceWhiteWithTransparency, vertical_lines_non_transparent
from colors import black,white,red,blue,green

def f1(image_path, angle):
    image = load_image(image_path)
    image = rotate_image(image, angle)
    image = flip_horizontal(image)
    image = flip_vertical(image)
    image = lines_horizontal(image, red, line_thickness=1)
    image = lines_vertical(image, blue, line_thickness=1)
    image = dots(image, green, dot_spacing=2)
    display_image(image)
    save_image(image, "output.png")


def f2(image_path, gif_path, threshold):

    image_frames = gif_to_frames(image_path) # Trying something out
    gif_frames = gif_to_frames(gif_path)
    newFrames = []
    for i in range(len(gif_frames)):
        frame1 = gif_frames[i]
        frame2 = image_frames[i % len(image_frames)]  # Loop through image frames if fewer than gif frames

        binary_image1 = toBinaryImage(frame1, threshold)
        binary_image2 = toBinaryImage(frame2, threshold)

        white_image = replaceBlackWithTransparency(binary_image1)
        black_image = replaceWhiteWithTransparency(binary_image2)

        verticalImageRed = vertical_lines_non_transparent(white_image, red, line_thickness=1)
        verticalImageGreen = vertical_lines_non_transparent(black_image, green, line_thickness=1)
        horizontalImageBlue = horizontal_lines_non_transparent(white_image, blue, line_thickness=1)
        horizontalImageWhite = horizontal_lines_non_transparent(black_image, white, line_thickness=1)

        overlayed_image_white = overlay_image(white_image, verticalImageRed, position=(0, 0))
        #overlayed_image.show()
        overlayed_image_white = overlay_image(white_image, horizontalImageBlue, position=(0, 0))
        #overlayed_image.show()
        overlayed_image_black = overlay_image(black_image, verticalImageGreen, position=(0, 0))
        #overlayed_image.show()
        overlayed_image_black = overlay_image(black_image, horizontalImageWhite, position=(0, 0))
        #overlayed_image.show()

        overlayed_image = overlay_image(overlayed_image_white, overlayed_image_black, position=(0, 0))

        newFrames.append(overlayed_image)
    print(f"Processed {len(newFrames)} frames and saved to output.gif")
    newFrames[0].save('output.gif', save_all=True, append_images=newFrames[1:], optimize=False, duration=100, loop=0)

f2("media/face.gif", "media/face.gif", 100)
