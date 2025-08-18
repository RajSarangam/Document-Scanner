# Document-Scanner
Automated document scanner using homography and perspective transformation techniques.

# 📄 Document Scanner  

**Automated document scanner using OpenCV — detects and warps documents into a top-down scanned view.**  

---

## 📌 Overview  
This project implements an **automated document scanner** using **homography and perspective transformation techniques**.  
Instead of manually selecting four corner points, the program automatically detects and warps the document into a top-down view — similar to scanning apps on mobile devices.  

---

## 🛠️ Pipeline  

### 1. Preprocessing & Contour Detection  
- Convert input image to grayscale  
- Apply blurring & edge detection (e.g., Canny)  
- Find contours and identify the largest one (likely the document)  

### 2. Contour Approximation  
- Approximate the contour to a 4-point polygon  
- Ensure points are ordered (top-left, top-right, bottom-right, bottom-left)  

### 3. Perspective Transformation  
- Compute homography using the 4 detected points  
- Warp the perspective to produce a flat, top-down view of the document  

---

## 🚀 Highlights  
- Fully automated — no manual marking of points  
- Works on images of documents captured at an angle  
- Produces a clean, aligned, and warped document output  

---
