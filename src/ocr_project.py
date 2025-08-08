import easyocr
import cv2
import matplotlib.pyplot as plt
import os

# 이미지 경로
img_folder = '../img/road_sign'

# OCR
reader = easyocr.Reader(['ko', 'en'], gpu=False)
#img = cv2.imread(img_path)
#result = reader.readtext(imgs)

# 분류 기준 카테고리
sign = {
    '정지': {
        'keywords': ['정지', 'STOP'],
        'message': '정지하세요.'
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
        'message': '보행자 보호 구간'
    }
}

# 신뢰도 기준
THRESHOLD = 0.5
for file in os.listdir(img_folder):
    if file.lower().endswith(('.jpg', '.png', 'jpeg')):
        img_path = os.path.join(img_folder, file)
        img = cv2.imread(img_path)
        result = reader.readtext(img)

        for bbox, text, conf in result:
            if conf >= THRESHOLD:
                matched = False
                for keyword in sign:
                    if keyword in text:
                        print(f"{sign[keyword]} (인식 테스트 : '{text}')")
                        matched = True
                        break
        
                if not matched:
                    continue

                # 시각화
                pt1 = tuple(map(int, bbox[0]))
                pt2 = tuple(map(int, bbox[2]))
                cv2.rectangle(img, pt1, pt2, (0, 255, 0), 2)
                #cv2.putText(img, text, (pt1[0], pt1[1]-10), cv2.FONT_HERSHEY_SIMPLEX,0.7, (0, 0, 255), 2)
        
        # 결과 출력
        plt.figure(figsize=(10,10))
        plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
        plt.axis('off')
        plt.show()