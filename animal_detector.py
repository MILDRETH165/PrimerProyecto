import cv2
import sys

if len(sys.argv) < 2:
    print("Usage: python animal_detector.py <image_path>")
    sys.exit(1)

image_path = sys.argv[1]

# Load cascades
cat_cascade = cv2.CascadeClassifier('haarcascade_frontalcatface.xml')
dog_cascade = cv2.CascadeClassifier('dog_cascade.xml')

# Read image
img = cv2.imread(image_path)
if img is None:
    print("Image not found")
    sys.exit(1)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect cats
cat_faces = cat_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
for (x, y, w, h) in cat_faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
    cv2.putText(img, 'Cat', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,0,0), 2)

# Detect dogs
dog_faces = dog_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
for (x, y, w, h) in dog_faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
    cv2.putText(img, 'Dog', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)

# Save
output_path = 'detected_' + image_path
cv2.imwrite(output_path, img)
print(f"Detection complete. Check {output_path}")