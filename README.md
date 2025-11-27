# Image-Encryption-Tool
# 🔐 Image Encryption Tool (Pixel Manipulation)

This project implements a **simple image encryption and decryption tool** using pixel-level manipulation.  
The tool uses a basic mathematical transformation on each pixel to scramble (encrypt) and restore (decrypt) an image.

---

## 🚀 Features
- Encrypt any image using pixel shifting.
- Decrypt the encrypted image using the same key.
- User-friendly menu (Encrypt / Decrypt).
- Uses NumPy and PIL for image processing.
- Lightweight and easy to understand for beginners.

---

## 🧠 How It Works (Simple Explanation)

### 🔹 1. Convert Image → Pixel Array  
The program loads the image and converts it into a NumPy array where each pixel is an RGB value between **0 to 255**.

### 🔹 2. Encryption  
Each pixel gets modified using:

