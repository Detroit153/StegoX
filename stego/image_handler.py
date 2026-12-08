
from PIL import Image
import numpy as np


def inspect_image(image_path):

    # Open the image
    img = Image.open(image_path)

    print("===== STEGOX IMAGE ANALYSER =====")

    # Basic image information
    print("Format:", img.format)
    print("Dimensions:", img.size)
    print("Colour Mode:", img.mode)

    # Convert image into a NumPy array
    pixels = np.array(img)

    print("Array Shape:", pixels.shape)

    # Display the first pixel
    print("First Pixel:", pixels[0, 0])


if __name__ == "__main__":
    inspect_image("samples/test.png")
