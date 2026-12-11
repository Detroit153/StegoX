
from PIL import Image


def calculate_capacity(image_path):

    img = Image.open(image_path)

    width, height = img.size

    total_pixels = width * height

    # Three RGB channels, one bit per channel
    total_bits = total_pixels * 3

    total_bytes = total_bits // 8

    print("Image dimensions:", width, "x", height)
    print("Total pixels:", total_pixels)
    print("Theoretical capacity:", total_bytes, "bytes")
    print("Capacity in KiB:", round(total_bytes / 1024, 2))


calculate_capacity("samples/test.png")
