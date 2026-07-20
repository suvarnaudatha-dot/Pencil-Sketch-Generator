# ✏️ Pencil Sketch Generator

A Python-based computer vision application that converts images into realistic pencil sketches using **OpenCV**. The application supports both **image input** and **real-time webcam input**, allowing users to transform photos into pencil sketch effects.

## 🚀 Features

* 🖼️ Convert existing images into pencil sketches
* 📷 Capture live video using a webcam
* ✏️ Generate pencil sketch effects using OpenCV
* ⚡ Real-time webcam processing
* 💾 Save generated pencil sketches
* 🐍 Simple Python-based implementation
* 🎨 Easy-to-use and beginner-friendly project

## 🛠️ Technologies Used

* **Python**
* **OpenCV (cv2)**
* **NumPy**

## ⚙️ How It Works

The application processes an image through multiple computer vision operations:

1. 📥 Load an image or capture frames from a webcam.
2. 🎨 Convert the image from color to grayscale.
3. 🔄 Invert the grayscale image.
4. 🌫️ Apply Gaussian Blur to the inverted image.
5. ✏️ Blend the grayscale image with the blurred image using image division.
6. 🖼️ Generate the final pencil sketch effect.
7. 💾 Save or display the resulting sketch.

## 📂 Project Structure

```text
Pencil-Sketch-Generator/
│
├── pencil_sketch.py
├── input/
│   └── sample.jpg
│
├── output/
│   └── sketch.jpg
│
├── requirements.txt
├── README.md
└── LICENSE
```

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/suvarnaudatha-dot/Pencil-Sketch-Generator.git
```

### 2. Navigate to the Project Directory

```bash
cd Pencil-Sketch-Generator
```

### 3. Install Required Libraries

```bash
pip install opencv-python numpy
```

Or install all dependencies using:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Run the Python program:

```bash
python pencil_sketch.py
```

The application will process the selected image or webcam input and generate a pencil sketch.

## 🎯 Applications

* 🖼️ Photo-to-sketch conversion
* 🎨 Digital art creation
* 📸 Image processing
* 🧠 Computer vision learning
* 🎓 Educational projects
* 🔬 OpenCV experimentation

## 🌟 Future Enhancements

* Add a graphical user interface (GUI)
* Add multiple artistic filters
* Add brightness and contrast controls
* Add real-time sketch intensity adjustment
* Add support for video-to-sketch conversion
* Create a web-based version
* Add downloadable sketch results

