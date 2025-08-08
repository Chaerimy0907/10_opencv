import cv2
import os
import easyocr
import matplotlib.pyplot as plt

# 표지판 카테고리 설정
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



# import easyocr
# import cv2
# import matplotlib.pyplot as plt
# import os

# # 이미지 경로
# img_folder = '../img/road_sign'

# # OCR
# reader = easyocr.Reader(['ko', 'en'], gpu=False)
# #img = cv2.imread(img_path)
# #result = reader.readtext(imgs)

# # 분류 기준 카테고리별 키워드 및 메세지
# sign = {
#     '정지': {
#         'keywords': ['정지', 'STOP'],
#         'message': '정지하세요.'
#     },
#     '진입 금지': {
#         'keywords': ['진입금지', '진 입금지', '진입 금지', '진입금 지', '진 입금 지'],
#         'message': '진입 금지 구역'
#     },
#     '주차 금지': {
#         'keywords': ['주차금지', '주 차금지', '주차 금지', '주차금 지', '주 차금 지'],
#         'message': '주차 금지 구역'
#     },
#     '속도 제한': {
#         'keywords': ['20', '30', '50', '60', '70'],
#         'message': '속도 제한 구간'
#     },
#     '보행자': {
#         'keywords': ['보행자', '보 행자', '보행 자'],
#         'message': '보행자 보호 구간'
#     }
# }

# # 신뢰도 기준
# THRESHOLD = 0.5

# # 이미지 하나씩 처리
# for file in os.listdir(img_folder):
#     if file.lower().endswith(('.jpg', '.png', 'jpeg')):
#         img_path = os.path.join(img_folder, file)
#         img = cv2.imread(img_path)

#         # OCR 실행
#         result = reader.readtext(img)

#         # 이미 출력한 경고 카테고리 추적
#         shown_categories = set()

#         # 인식된 텍스트 처리
#         for bbox, text, conf in result:
#             if conf >= THRESHOLD:
#                 te
#                 matched = False
#                 for category, info in sign.items():
#                     for keyword in info['keywords']:
#                         if keyword.lower() in text.lower():
#                             print(f"{info['message']} (인식 테스트 : '{text}')")
#                             matched = True
#                             break
#                     if matched:
#                         break
#                 if not matched:
#                     print('분류 불가')

#                 # 시각화용 사각형
#                 pt1 = tuple(map(int, bbox[0]))
#                 pt2 = tuple(map(int, bbox[2]))
#                 cv2.rectangle(img, pt1, pt2, (0, 255, 0), 2)
#                 #cv2.putText(img, text, (pt1[0], pt1[1]-10), cv2.FONT_HERSHEY_SIMPLEX,0.7, (0, 0, 255), 2)
        
#         # 결과 출력
#         plt.figure(figsize=(10,10))
#         plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
#         plt.axis('off')
#         plt.show()