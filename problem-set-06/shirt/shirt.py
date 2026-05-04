'''
In a file called shirt.py, implement a program that expects exactly two command-line arguments:

in sys.argv[1], the name (or path) of a JPEG or PNG to read (i.e., open) as input
in sys.argv[2], the name (or path) of a JPEG or PNG to write (i.e., save) as output
The program should then overlay shirt.png (which has a transparent background) on the input after resizing and cropping
the input to be the same size, saving the result as its output.

Open the input with Image.open, per pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.open, resize and crop
the input with ImageOps.fit, per pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit, using default
values for method, bleed, and centering, overlay the shirt with Image.paste,
per pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste, and save the result with Image.save,
per pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.save.

The program should instead exit via sys.exit:

if the user does not specify exactly two command-line arguments,
if the input’s and output’s names do not end in .jpg, .jpeg, or .png, case-insensitively,
if the input’s name does not have the same extension as the output’s name, or
if the specified input does not exist.
Assume that the input will be a photo of someone posing in just the right way, like these demos, so that, when they’re
resized and cropped, the shirt appears to fit perfectly.

If you’d like to run your program on a photo of yourself, first drag the photo over to VS Code’s file explorer, into the
same folder as shirt.py. No need to submit any photos with your code. But, if you would like, you’re welcome (but not expected)
to share a photo of yourself wearing your virtual shirt in any of CS50’s communities!

Hints
Note that you can determine a file’s extension with os.path.splitext, per docs.python.org/3/library/os.path.html#os.path.splitext.
Note that open can raise a FileNotFoundError, per docs.python.org/3/library/exceptions.html#FileNotFoundError.
Note that the Pillow package comes with quite a few classes and methods, per pypi.org/final-project/Pillow. You might find its handbook and reference helpful to skim. You can install the package with:
pip install Pillow
You can open an image (e.g., shirt.png) with code like:

shirt = Image.open("shirt.png")
You can get the width and height, respectively, of that image as a tuple with code like:

size = shirt.size
And you can overlay that image on top of another (e.g., photo) with code like

photo.paste(shirt, shirt)
wherein the first shirt represents the image to overlay and the second shirt represents a “mask” indicating which pixels
in photo to update.

Note that you can open an image (e.g., shirt.png) in VS Code by running
code shirt.png
or by double-clicking its icon in VS Code’s file explorer.
'''

import sys
import os
from PIL import Image, ImageOps

def main():
    if len(sys.argv) != 3:
        if len(sys.argv) < 3:
            print("Too few command-line arguments")
            sys.exit(1)
        else:
            print("Too many command-line arguments")
            sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Check extensions
    suffixes = {".jpg", ".jpeg", ".png"}
    input_suffix = os.path.splitext(input_file)[1].lower()
    output_suffix = os.path.splitext(output_file)[1].lower()

    if input_suffix not in suffixes or output_suffix not in suffixes:
        print("Invalid input")
        sys.exit(1)

    if input_suffix != output_suffix:
        print("Input and output have different extensions")
        sys.exit(1)


    try:
        with Image.open(input_file) as image:
            with Image.open("shirt.png") as shirt:
                image = ImageOps.fit(image, shirt.size)     # Resize and crop to the size of shirt
                image.paste(shirt, (0, 0), shirt)           # Paste shirt to as mask
                image.save(output_file)
    except FileNotFoundError:
        print("Input does not exist")
        sys.exit(1)


if __name__ == "__main__":
    main()
