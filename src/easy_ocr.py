import easyocr
import cv2
import numpy as np
import matplotlib.pyplot as plt

img_path = '../img/korean_tra.jpg'
reader = easyocr.Reader(['ko', 'en'], gpu=False)
img = cv2.imread(img_path)
result = reader.readtext(img)

# 1. 이미지 불러오기
#plt.figure(figsize=(8,8))
#plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
#plt.show()

# 2. 이미지 텍스트 인식
result = reader.readtext(img_path)
print(result)

# 3. 인식된 텍스트 확인해보기
THRESHOLD = 0.5

for bbox, text, conf in result:
    if conf >= THRESHOLD:
        print(text)
        pt1 = tuple(map(int, bbox[0]))
        pt2 = tuple(map(int, bbox[2]))
        cv2.rectangle(img, pt1, pt2, color=(0, 255, 0), thickness=2)
plt.figure(figsize=(8,8))
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.axis('off')
plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()