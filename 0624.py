# 삽입. 삭제: 나머지 칸이 자동으로 줄어든다/들어낸다. 0

# 리스트 튜플 딕셔너라• [ ] {} ()
# spending = [25, 36, 8, 53, 10, 100]

#각 원소(방)의 위치를 의미하는 숫자-index - 0

# for / while(무한 반복) round
# round: 반올림할 숫자가 정확히 .5일때는 가장 가까운 짝수 정수로 반올림한다
# 0.5->0    1.5->2    123 -> 120
# i = 0
# for x in spending:
#   x = round (x * 1.1,2)
#   spending[i] = x
#   i += 1
#
# print(spending)
# ------------------------
# spending = [25, 36, 8, 53, 10, 100]
# for i in range(6):
#   print(spending[i])
# ------------------------******
# 키보드로 학생 6명의 점수를 입력한다
# 평균을 출력한다. 소수점 이하 2자리까지 출력한다
# score = []
#
# while len(score) < 6:
#   # 1. 일단 무한 반복으로 입력을 시도합니다.
#   while True:
#     data = input(f"{len(score) + 1}번째 점수 입력 (0~9): ")
#
#     # 숫자인지 확인하고 범위 체크까지 한 번에 처리
#     if data.isdigit() and 0 <= int(data) <= 9:
#       score.append(int(data))
#       break  # 올바른 값이면 안쪽 반복문을 탈출합니다.
#     else:
#       print("잘못된 입력입니다. 0~9 사이의 숫자만 입력하세요.")
#
# print("최종 점수:", score)
# -----------------------------------------------------
# 문자열 -> 파이썬은 리스트 형식으로 인지한다.

# data = "2026-06-24"
# a = data[:4]
# b = data[5:-3]
# c = data[-2:]
# print(f"{a}년 {b}월 {c}일")
# ------------------------
# num = input("주민번호를 입력해주세요. : ")
#
# birth_data = num[:6]
# gender_code = num[-7]
#
# if gender_code == '1' or gender_code =='2':
#     full_year = "19"
# else:
#   full_year="20"
#
# if gender_code == '1' or gender_code =='3':
#     gender = "남성"
# else:
#   gender="여성"
#
#
#
# print(f"생년월일 : {full_year + birth_data}")
# print(f"성별 : {gender}")
# ------------------------
# a="나는야 우주최강"
# print(a.split())
#
# data = "2021-04-15"
# print(data.split('-'))
#
# # 회원의 전화번호를 하나의 문자열로 입력 받는다
# # 예 : 010-5555-9999 010-777-9999
# # 입력받은 전화 번호를 3가지로 분리하자
#
# phone = "010-5216-2390"
# print(phone.split('_'))
# ------------------------
# email = input("이메일을 입력하시오. : ")
# parts = email.split('@')
#
# if len(parts) == 2:
#   user_id = parts[0]
#   domain = parts[1]
#
#   print(f"아이디 : {user_id}")
#   print(f"도메인 : {domain}")
# else:
#   print(f"올바른 이메일 형식이 아닙니다. '@'를 포함해서 입력해주세요.")
# ------------------------
# 잘못 됐을 때 반복되게*************************숙제**************************************************
# email = input("이메일을 입력하시오. : ")
#
# while len(email):
#   while True:
#     parts = email.split('@')
#
#     if len(parts) ==2:
#       user_id = parts[0]
#       domain = parts[1]
#       print(f"아이디 : {user_id}")
#       print(f"도메인 : {domain}")
#       break
#     else:
#       print(f"올바른 이메일 형식이 아닙니다. '@'를 포함해서 입력해주세요.")
# -----------------------------------------------------
# 오름차순/내림차순 True

# ------------------------
# 성적처리-무한반복
# scores = []
#
# print("정수를 입력하시오. (종료하려면 'q'를 입력하시오.)")
#
# while True:
#   data = input(f"{len(scores)+1}번째 점수 : ")
#   if data.lower()=='q':
#     break
#   if data.isdigit():
#     scores.append(int(data))
#   else:
#     print("올바른 숫자만 입력하시오.")
#
# if len(scores)>0:
#   total = sum(scores)
#   average = total/len(scores)
#   scores.sort(reverse=True)
#
#   print(bwst_score)
#   print(f"평균 : {average:.2f}")
# else:
#   print("입력된 점수가 없습니다.")
# ------------------------
# 맛집/장소 정리 도우미
# 사용작 가고싶은 곳들을 자유롭게 압력하고, 이를 가나다순으로 깔끔하게 정리하는 프로그램

# places=[]
# print("가보고 싶은 맛집이나 장소를 입력하세요(종료하려면 '끝'을 입력하시오.)")
# while True:
#   name = input(f"{len(places)+1}번째 장소 : ")
#   if name =='끝':
#     break
#   places.append(name)
# places.sort()
#
# for i, place in enumerate(places, 1):
#   print(f"{i}. {place}")

# -----------------------------------------------------

# 키보드에서 '끝'이 입력되면 프로그램 종료!!!

# 입력 받은 학생의 이름이 없으면 새롭게 추가한다.

# 입력 받은 학생의 이름이 있으면 점수를 수정한다.

# midterm={"도윤": 43, "하원" : 82, "시우": 76, "지유" : 62, "주원" : 94}
#
# print ("종료하려면 '끝'을 입력하세요.")
# while True:
#   name= input("학생 이름을 입력하세요: ")
#
#   if name == '끝':
#     print ("프로그램을 종료합니다.")
#     break
#   score = int (input(f"{name} 학생의 점수를 입력하세요: "))
#
#   midterm[name] = score
#   print(f"현재 점수 현황: {midterm}")
#
# print(f"최종 결과: {midterm}")

# =========================================================
# class 클래스명 :
#   def __init__(self, a, b):
#     속성1 = a
#     속성2 = b
#
#   def 메서드1():
#     def 메서드2():
#
# 객체이름 = 클래스이름()
# =========================================================

# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color
#
# my_car = Car('현대', 'blue')
# your_car = Car("기아", "빨간색")
#
# print(my_car.brand, my_car.color)
# print(your_car.brand, your_car.color)