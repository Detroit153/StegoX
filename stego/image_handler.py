
from PIL import Image
import numpy as np


def inspect_image(image_path):

    # Step 1: Open the image
    img = Image.open(image_path)

    print("\n--- IMAGE INFORMATION ---")

    print("Format:", img.format)
    print("Dimensions:", img.size)
    print("Original mode:", img.mode)

    # Step 2: Convert to RGB
    img = img.convert("RGB")

    # Step 3: Convert to NumPy array
    pixels = np.array(img)

    print("Array shape:", pixels.shape)
    print("Data type:", pixels.dtype)

    # Step 4: Access the first pixel
    print("\nFirst pixel:", pixels[0, 0])

    # Step 5: Make a copy before modifying
    modified_pixels = pixels.copy()

    # Step 6: Modify the red channel of first pixel
    original_value = int(modified_pixels[0, 0, 0])

    modified_pixels[0, 0, 1] = min(
        original_value + 1, 255
    )

    print("Modified pixel:", modified_pixels[0, 0])

    # Step 7: Convert array back into an image
    modified_img = Image.fromarray(modified_pixels)

    # Step 8: Save the modified image
    modified_img.save("samples/modified.png")

    print("\nModified image saved successfully!")


if __name__ == "__main__":
    inspect_image("samples/test.png")
