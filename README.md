# 한글 교통 표지판 인식하기

## 코드
```python
import cv2
import os
import easyocr
import matplotlib.pyplot as plt

# 표지판 카테고리 설정
sign = {
    '정지': {
        'keywords': ['정지', 'STOP'],
        'message': '정지'
    },
    '진입 금지': {
        'keywords': ['진입금지', '진 입금지', '진입 금지', '진입금 지', '진 입금 지'],
        'message': '진입 금지 구역'
    },
    '주차 금지': {
        'keywords': ['주차금지', '주 차금지', '주차 금지', '주차금 지', '주 차금 지'],
        'message': '주차 금지 구역'
    },
    '속도 제한': {
        'keywords': ['20', '30', '50', '60', '70'],
        'message': '속도 제한 구간'
    },
    '보행자': {
        'keywords': ['보행자', '보 행자', '보행 자'],
        'message': '보행자 전용 도로'
    }
}

# 텍스트에서 카테고리 판별 함수
def detect_sign(text, shown_categories):
    text_lower = text.lower()
    for category, info in sign.items():
        if category in shown_categories:
            continue
        for keyword in info['keywords']:
            if keyword.lower() in text_lower:
                return category
    return None

# 이미지 처리 함수
def process_img(img_path, reader):
    img = cv2.imread(img_path)
    img_copy = img.copy()
    result = reader.readtext(img)
    shown_categories = set()

    for bbox, text, conf in result:
        if conf < 0.5:
            continue

        # 카테고리 판별
        category = detect_sign(text, shown_categories)
        if category:
            print(f"{sign[category]['message']}")
            shown_categories.add(category)

        pt1 = tuple(map(int, bbox[0]))
        pt2 = tuple(map(int, bbox[2]))
        cv2.rectangle(img_copy, pt1, pt2, (0, 255, 0), 2)

    # 이미지 시각화
    plt.figure(figsize=(8, 8))
    plt.imshow(cv2.cvtColor(img_copy, cv2.COLOR_BGR2RGB))
    plt.axis('off')
    plt.show()

# 폴더 내 모든 이미지 처리 함수
def process_folder(folder_path):
    reader = easyocr.Reader(['ko', 'en'], gpu=False)
    img_files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]

    for file in img_files:
        process_img(os.path.join(folder_path, file), reader)

# 실행
if __name__=='__main__':
    # 이미지 폴더 경로
    process_folder('../img/road_sign')
```

---   

   
## 실행 결과
<img width="802" height="868" alt="1" src="https://github.com/user-attachments/assets/2bf6c76f-e72d-4e3f-a7f2-d14e65453065" />   


<img width="802" height="868" alt="2" src="https://github.com/user-attachments/assets/538a180d-462f-4596-bba8-f8033928b95e" />   


<img width="802" height="868" alt="3" src="https://github.com/user-attachments/assets/124c4539-7870-40e1-9248-3427bf6a771b" />   


<img width="802" height="868" alt="image" src="https://github.com/user-attachments/assets/91fd4dd5-4002-4aeb-ac21-0399ec9201a1" />
   

<img width="802" height="868" alt="5" src="https://github.com/user-attachments/assets/995293d4-8c22-4a08-895c-6a32074b4111" />   


<img width="144" height="90" alt="6" src="https://github.com/user-attachments/assets/6d85cd54-5feb-44f6-b4d1-781d4d7ba784" />





