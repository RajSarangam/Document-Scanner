# Enter your code here
# Document Scanner Project

import cv2
import numpy as np

# Load the image
image_path = "scanned-form.jpg"  # Update if necessary
image = cv2.imread(image_path)
image_org = image.copy()

if image is None:
    raise ValueError("Error loading image. Check the file path.")

# Resize for better processing
image_resized = image.copy()
                           
# Convert to grayscale
gray = cv2.cvtColor(image_resized, cv2.COLOR_BGR2GRAY)

# Apply Gaussian Blur to reduce noise
gray = cv2.GaussianBlur(gray, (5, 5), 0)

# Use adaptive thresholding
binary = cv2.adaptiveThreshold(
    gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2
)

debug_image = image.copy()
cv2.drawContours(debug_image, [document_contour.astype(int)], -1, (0, 255, 0), 3)
cv2.imwrite("debug_contours.jpg", debug_image)

# Find contours
contours, _ = cv2.findContours(binary, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

# Sort contours by area and keep the largest reasonable one
contours = sorted(contours, key=cv2.contourArea, reverse=True)

# Detect the largest quadrilateral
document_contour = None
for contour in contours:
    perimeter = cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, 0.02 * perimeter, True)
    
    if len(approx) == 4:  # Ensure we have a quadrilateral
        document_contour = approx
        break

if document_contour is None:
    raise ValueError("Could not detect a valid document contour. Adjust contour detection.")

# Order the detected points properly
def order_points(pts):
    pts = pts.reshape(4, 2)  # Ensure correct shape
    rect = np.zeros((4, 2), dtype="float32")

    s = pts.sum(axis=1)
    diff = np.diff(pts, axis=1)

    rect[0] = pts[np.argmin(s)]  # Top-left
    rect[2] = pts[np.argmax(s)]  # Bottom-right
    rect[1] = pts[np.argmin(diff)]  # Top-right
    rect[3] = pts[np.argmax(diff)]  # Bottom-left

    return rect

ordered_pts = order_points(document_contour)

# Compute new width and height
width_a = np.linalg.norm(ordered_pts[2] - ordered_pts[3])
width_b = np.linalg.norm(ordered_pts[1] - ordered_pts[0])
max_width = int(max(width_a, width_b))

height_a = np.linalg.norm(ordered_pts[1] - ordered_pts[2])
height_b = np.linalg.norm(ordered_pts[0] - ordered_pts[3])
max_height = int(max(height_a, height_b))

# Ensure valid dimensions
if max_width < 100 or max_height < 100:
    raise ValueError("Detected document dimensions are too small. Adjust preprocessing.")

# Define destination points
dst_pts = np.array([
    [0, 0], 
    [max_width - 1, 0], 
    [max_width - 1, max_height - 1], 
    [0, max_height - 1]
], dtype="float32")

# Compute homography matrix
H, status = cv2.findHomography(ordered_pts, dst_pts)

if H is None or H.shape != (3, 3):
    raise ValueError("Homography matrix calculation failed. Check detected points.")

# Apply perspective warp
rectified_image = cv2.warpPerspective(image, H, (max_width, max_height))

# Save the rectified image
output_path = "rectified-form.jpg"
cv2.imwrite(output_path, rectified_image)
print("Rectification complete. Saved as rectified-form.jpg.")

# Ensure width is 500 pixels while maintaining aspect ratio
final_width = 500
aspect_ratio = max_height / max_width
final_height = int(final_width * aspect_ratio)
#print("Final Width:", final_width, "Final Height:", final_height)

# Resize the rectified image
rectified_resized = cv2.resize(rectified_image, (final_width, final_height))

# Save the final resized image
cv2.imwrite("rectified-form-resized.jpg", rectified_resized)

print("Resizing the rectified image to 500 pixels Width is complete. Saved as rectified-form-resized.jpg.")