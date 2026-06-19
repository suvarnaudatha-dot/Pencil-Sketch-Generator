import cv2
import tkinter as tk
from tkinter import filedialog
import numpy as np
import time


# Function to choose the file
def choose_file():
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    file_path = filedialog.askopenfilename()
    root.destroy()
    return file_path


# Function to display multiple images in a grid
def display_images(images, titles, grid_size=(2, 2),
                   window_name="Images", window_size=(800, 600)):

    grid_rows, grid_cols = grid_size
    cell_height = window_size[1] // grid_rows
    cell_width = window_size[0] // grid_cols

    # Create a blank grid
    grid_image = np.zeros(
        (window_size[1], window_size[0], 3),
        dtype=np.uint8
    )

    # Place each image in the grid
    for idx, (img, title) in enumerate(zip(images, titles)):
        row = idx // grid_cols
        col = idx % grid_cols

        resized_img = cv2.resize(img, (cell_width, cell_height))

        if len(resized_img.shape) == 2:
            resized_img = cv2.cvtColor(
                resized_img,
                cv2.COLOR_GRAY2BGR
            )

        y1 = row * cell_height
        y2 = (row + 1) * cell_height
        x1 = col * cell_width
        x2 = (col + 1) * cell_width

        grid_image[y1:y2, x1:x2] = resized_img

        cv2.putText(
            grid_image,
            title,
            (x1 + 10, y1 + 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            1,
            cv2.LINE_AA
        )

    cv2.imshow(window_name, grid_image)
    cv2.waitKey(1)


# Capture image from webcam
def capture_image():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Cannot open webcam")
        return None

    print("Press SPACE to capture the image.")

    frame = None

    while True:
        ret, frame = cap.read()

        if not ret:
            print("Failed to capture image")
            break

        cv2.imshow("Press SPACE to Capture", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == 32:  # Space key
            break

    cap.release()
    cv2.destroyAllWindows()

    return frame


# Function to process image into pencil sketch
def process_image(image):

    images = [
        image,
        np.zeros_like(image),
        np.zeros_like(image),
        np.zeros_like(image)
    ]

    titles = [
        "Original Image",
        "Gray Image",
        "Inverted Image",
        "Pencil Sketch"
    ]

    # Original
    display_images(images, titles)
    time.sleep(2)

    # Grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    images[1] = cv2.cvtColor(gray_image, cv2.COLOR_GRAY2BGR)
    display_images(images, titles)
    time.sleep(2)

    # Inverted
    inverted_image = 255 - gray_image
    images[2] = cv2.cvtColor(inverted_image, cv2.COLOR_GRAY2BGR)
    display_images(images, titles)
    time.sleep(2)

    # Blur + Sketch
    blurred = cv2.GaussianBlur(inverted_image, (21, 21), 0)
    inverted_blurred = 255 - blurred

    pencil_sketch = cv2.divide(
        gray_image,
        inverted_blurred,
        scale=256.0
    )

    images[3] = cv2.cvtColor(
        pencil_sketch,
        cv2.COLOR_GRAY2BGR
    )

    display_images(images, titles)

    print("Processing completed!")
    print("Press any key on the image window to exit.")

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# Main function
def main():

    while True:
        choice = input(
            "Enter 'F' for file image or 'C' for webcam capture: "
        ).strip().upper()

        if choice in ["F", "C"]:
            break

        print("Invalid choice. Please enter F or C.")

    if choice == "F":

        image_path = choose_file()

        if not image_path:
            print("No file selected.")
            return

        image = cv2.imread(image_path)

        if image is None:
            print("Failed to load image.")
            return

    else:

        image = capture_image()

        if image is None:
            print("No image captured.")
            return

    process_image(image)


if __name__ == "__main__":
    main()