# 맞춤형 다이어트 도움 프로그램

# 맞춤형 다이어트 도움 프로그램

foods = {
    "김밥": {"calorie": 450, "type": "한식"},
    "참치김밥": {"calorie": 500, "type": "한식"},
    "치즈김밥": {"calorie": 530, "type": "한식"},

    "샐러드": {"calorie": 250, "type": "가벼운식단"},
    "닭가슴살": {"calorie": 165, "type": "단백질"},
    "고구마": {"calorie": 130, "type": "가벼운식단"},
    "현미밥": {"calorie": 320, "type": "한식"},

    "라면": {"calorie": 500, "type": "분식"},
    "불닭볶음면": {"calorie": 530, "type": "분식"},
    "짜장면": {"calorie": 700, "type": "중식"},
    "짬뽕": {"calorie": 650, "type": "중식"},

    "햄버거": {"calorie": 550, "type": "패스트푸드"},
    "치킨": {"calorie": 700, "type": "패스트푸드"},
    "피자": {"calorie": 800, "type": "패스트푸드"},

    "떡볶이": {"calorie": 450, "type": "분식"},
    "순대": {"calorie": 300, "type": "분식"},

    "계란": {"calorie": 80, "type": "단백질"},
    "바나나": {"calorie": 90, "type": "간식"},
    "사과": {"calorie": 100, "type": "간식"},
    "요거트": {"calorie": 120, "type": "간식"},

    "연어": {"calorie": 250, "type": "단백질"},
    "스테이크": {"calorie": 600, "type": "단백질"},

    "파스타": {"calorie": 650, "type": "양식"},
    "샌드위치": {"calorie": 400, "type": "간단식"},
    "초밥": {"calorie": 500, "type": "일식"}
}

print("===== 맞춤형 다이어트 도움 앱 =====")

# 1. 사용자 정보 입력
name = input("이름을 입력하세요: ")
gender = input("성별을 입력하세요 남자/여자: ")
age = int(input("나이를 입력하세요: "))
height = float(input("키(cm)를 입력하세요: "))
weight = float(input("몸무게(kg)를 입력하세요: "))

print("\n활동량을 선택하세요")
print("1. 거의 안 움직임")
print("2. 보통")
print("3. 운동 자주 함")
activity = input("번호 입력: ")

goal = input("목표를 입력하세요 감량/유지/근육증가: ")

allergy = input("알레르기 있는 음식이 있나요? 없으면 없음 입력: ")
dislike = input("싫어하는 음식이 있나요? 없으면 없음 입력: ")

food_style = input("선호 식단을 입력하세요 한식/가벼운식단/단백질/간단식: ")

# 2. 기초대사량 계산
if gender == "남자":
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * height - 5 * age - 161

# 3. 활동량 반영
if activity == "1":
    daily_calorie = bmr * 1.2
elif activity == "2":
    daily_calorie = bmr * 1.55
else:
    daily_calorie = bmr * 1.725

# 4. 목표 반영
if goal == "감량":
    daily_calorie -= 300
elif goal == "근육증가":
    daily_calorie += 300

daily_calorie = int(daily_calorie)

print("\n===== 사용자 분석 결과 =====")
print(name, "님의 하루 권장 칼로리는 약", daily_calorie, "kcal 입니다.")

# 5. 맞춤형 식단 추천
print("\n===== 맞춤형 추천 식단 =====")

recommended = []

for food in foods:
    if allergy != "없음" and allergy in food:
        continue
    if dislike != "없음" and dislike in food:
        continue
    if foods[food]["type"] == food_style:
        recommended.append(food)

if len(recommended) == 0:
    print("조건에 맞는 식단이 부족해서 기본 식단을 추천합니다.")
    recommended = ["계란", "고구마", "닭가슴살 샐러드"]

for food in recommended:
    print("-", food, foods[food]["calorie"], "kcal")

#맞춤형 운동 추천
print("\n===== 맞춤형 운동 추천 =====")

exercise_time = int(input("하루 운동 가능 시간(분)을 입력하세요: "))

if goal == "감량":
    if exercise_time < 20:
        print("추천 운동: 빠르게 걷기 15분 + 스쿼트 20개")
    elif exercise_time < 40:
        print("추천 운동: 유산소 20분 + 스쿼트 30개 + 플랭크 1분")
    else:
        print("추천 운동: 러닝 30분 + 스쿼트 50개 + 플랭크 2분")

elif goal == "근육증가":
    if exercise_time < 20:
        print("추천 운동: 스쿼트 30개 + 푸쉬업 15개")
    elif exercise_time < 40:
        print("추천 운동: 스쿼트 50개 + 푸쉬업 30개 + 런지 30개")
    else:
        print("추천 운동: 하체 근력운동 30분 + 상체 근력운동 30분")

else:
    if exercise_time < 20:
        print("추천 운동: 가벼운 스트레칭 10분 + 산책 10분")
    elif exercise_time < 40:
        print("추천 운동: 산책 20분 + 전신 스트레칭 10분")
    else:
        print("추천 운동: 걷기 30분 + 요가 20분")

# 6. 음식 기록 기능
print("\n===== 오늘 먹은 음식 기록 =====")
print("음식 입력을 끝내려면 '종료'라고 입력하세요.")

total = 0
eaten_foods = []

while True:
    food = input("먹은 음식 입력: ")

    if food == "종료":
        break

    if food in foods:
        calorie = foods[food]["calorie"]
        total += calorie
        eaten_foods.append(food)
        print(food, calorie, "kcal 추가됨")
        print("현재 총 섭취 칼로리:", total, "kcal")
    else:
        print("등록되지 않은 음식입니다.")

# 7. 최종 결과
print("\n===== 오늘의 다이어트 결과 =====")
print("먹은 음식:", eaten_foods)
print("총 섭취 칼로리:", total, "kcal")
print("하루 권장 칼로리:", daily_calorie, "kcal")

# 8. 피드백
print("\n===== 맞춤 피드백 =====")

if total > daily_calorie:
    print("오늘 권장 칼로리를 초과했어요.")
    print("내일은 저녁을 조금 가볍게 먹는 것을 추천해요.")
elif total < daily_calorie - 500:
    print("오늘 섭취량이 너무 적을 수 있어요.")
    print("단백질과 탄수화물을 균형 있게 챙겨 먹는 것을 추천해요.")
else:
    print("오늘은 목표 칼로리에 잘 맞게 먹었어요!")

if goal == "감량":
    print("감량 목표이므로 고단백, 저칼로리 식단을 추천합니다.")
elif goal == "근육증가":
    print("근육 증가 목표이므로 단백질 섭취를 충분히 하는 것이 좋아요.")
else:
    print("유지 목표이므로 현재 식사 균형을 유지하는 것이 좋아요.")

print("\n프로그램을 종료합니다.")