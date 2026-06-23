# import random
#
# for abc in range(5):
#   print(random.randint(1,20))

# range(5)
# range(2,7)
# range(2,11,3)

# for i in range(10, 1, -3):
#   print(i)

# -----------------------------------------------------
# 1~100까지 홀수들 만의 합계
# total = 0
#
# for i in range(2, 101, 2):
#   total +=i
# print(total)
# -----------------------------------------------------
# 6의 약수 구하기
# n = 6
#
# for i in range(1, n + 1):
#   if n % i == 0:
#     print(i)

# for i in range(1, 7, 1):
#   if 6 % i == 0:
#     print(i)
# -----------------------------------------------------
# 키보드로 입력한 정수의 약수를 모두 출력하시오
# num= int(input("정수 입력하시오 : "))
# for i in range(1, num+1):
#   if num % i == 0:
#     print(i)

# -----------------------------------------------------
# emp = 3
# total = 0
# for i in range(emp):
#   rank = int(input("직급 : "))
#   basic = int(input("기본급 : "))
#   if rank >= 2:
#     bonus = basic * 0.3
#   else:
#     bonus = basic * 0.2
#   salary = basic + bonus
#   print(f"이번달 월급은 {salary:,.0f}원 입니다.")
#   total+=salary
# print(f"총 금액은 {total:,.0f}원 입니다.")
# -----------------------------------------------------
# 다음은 제시한 [조건]에 따라 경진대회 작품의  평가 점수를 구하는 프로그램 입니다. sum은 모든 심사 위원들의 평가 점수의 합을,  max_score는 최고 점수를 저장하는 변수 입니다.
# [조건] *심사위원 5명이 심사에 참가/ *심사의 공정성을 시하기 위하여 작품 평가 점수는 위원의 평가 점수 가운데 최고 점수를 뺀 나머지 점수들의 평균이다.

# judge = 5
# sum_score =0
# max_score=0
#
# for i in range(judge):
#   score = int(input("평가 점수를 입력하시오. : "))
#   sum_score += score
#   if score > max_score:
#     max_score = score
# a = (sum_score-max_score)/(judge-1)
# print(f"총 점수는 {sum_score:.0f}입니다.")
# print(f"최고 점수를 뺀 최고 점수는 {a:.2f}입니다")
# -----------------------------------------------------
# 나이와 안정 심박수를 이용해서 최대 운동 강도에 해당하는 목표 심박수를 계산하는 프로그램
# age = int(input("age: "))
# resting = int(input("resting: "))
#
# for i in range(40, 81, 10):
#   per = i / 100
#   target = (((220-age) - resting)*per)+resting
#   print(f"{target:.1f}")
# -----------------------------------------------------
# principal = int(input("원금을 입력하세요 (원): "))
# years = int(input("투자 기간을 입력하세요 (년): "))
#
# # 4%부터 8%까지 반복 (정수 4부터 8까지)
# for i in range(4, 9):
#   rate = i / 100  # 연이율을 소수점으로 변환 (0.04, 0.05 ...)
#   future_value = int(principal * ((1 + rate) ** years))
#
#   print(f"연이율 {i}% 일 때 {years}년 후 미래 자산: {future_value:,}원")
# -----------------------------------------------------
# a = 1
# while a<=3:
#   print(a)
#   a+=1
# -----------------------------------------------------
# 1~5 정수의 합계
# sum = 0
# a=1
# while a<=5:
#   sum+=a
#   a+=1
# print(sum)
# -----------------------------------------------------
# 무한 반복
# 마침표(.) > a.b : a 안에 소속된 b

# 키보드로 입력된 데이터가 '숫자 형식'인지 판별하자
# 회원가입 > 전화번호 입력

# while True:
#   answer = input("이름 또는 나이 또는 종료 : ")
#   if answer == "종료":
#     print("종료합니다.")
#     break
#   elif answer.isdigit():
#     print("숫자")
#   else:
#     print("문자")
# -----------------------------------------------------
# sum = 0
# money=int(input("저축 금액을 입력하시오. : "))
# day = 0
#
# while sum < 50000:
#   sum+=money
#   day+=1
#   money+=100
# print(day)
# -----------------------------------------------------
# 정수의 각 자릿수를 합게한 결과를 출력하시오.
# 234->2+3+4->9
# num=int(input("정수 : "))
# sum=0
# while num>0:
#   sum +=num % 10
#   num = num // 10
# print(sum)

# 다음 코드를 수정하시오 : 좌-> 우(반대로) :for
# num_str=input("정수 입력 : ")
# sum = 0
# for i in num_str :
#   sum = sum + int(i)
# print(sum)

# 왜 이렇게 바꾸면 큰 수부터 더해질까요?
# input()으로 "234'를 받으면 뇌와 파이썬은 이 문자열을 하나의 기차처럼 안식합니다.
# for i in num_str:을 실행하면 기차의 맨 앞 칸인 큰 자릿수부터 차례대로 꺼내오게 됩니다.
# 1회전: i= 2' (백의 자리) => sum에 2 더함
# 2회전: i= 3' (심의 자리) => sum에 3 더함
# 3회전: i= 4' (일의 자리) => sum에 4 더함
# -----------------------------------------------------
# 1부터 20까지의 정수 중에서 3의 배수를 출력하고, 3의 배수의 전체 합계를 출력

# sum = 0
# for i in range(1,21,) :
#   if i%3==0 :
#     print(i)
#     sum += i
# print(f"총 합계는 {sum}입니다.")
# -----------------------------------------------------
# 배열-사물함[ : : : : : ]
# 리스트 튜플-배열이긴하나 종류가 달라도 들어가고 중간에 빼고 끼고가 가능하다
# menus1 = ['우동', '라면', '김밥']
# print(menus1)
#
# menus2 =[]
# menus2.append("짜장")
# menus2.append("짬뽕")
# menus2.append("탕수육")
# print(menus2)
#
# cubes = []
# for x in range(1,11):
#   cubes.append(x*3)
# print(cubes)
#
# seq = []
# for x in range(1,101):
#   if x%7 == 0 :
#     seq.append(x)
# print(seq)
# ------------------------
# 70점 이상이면 합격, 아니면 불합격을 출력하시오.
# 5과목의 평균
# score = [71,80,60,90,65]
# result = []
# avg = 0
# total = 0
#
# for i in score:
#   total += i
#   if i>=70:
#     result.append("합격")
#   else:
#     result.append("불합격")
#
# print(result)
# print(f"{len(score)}가지 과목의 평균은 {total/ len(score):.1f}입니다.")
# ------------------------
# 시간대별 조도 센서 측정값 (1차원 리스트)
# illuminance_data = [80, 75, 45, 20, 50, 65, 15, 85]
# command_result = []

# 직전 가로등의 상태를 기억할 변수 (초기값은 "OFF")
# current_status = "OFF"
#
# for lux in illuminance_data:
#   if lux >= 70:
#     # 1. lux가 70 이상일 때 처리
#     current_status = "OFF"
#   elif lux<30:
#     # 2. lux가 30 미만일 때 처리
#     current_status = "ON"
    # 3. 그 외의 구간(30~69)일 때 처리 (current_status 유지)
  # 조도에 따라 결정된 current_status를 결과 리스트에 추가해야 합니다.
#   command_result.append(current_status)
#
# print("조도 데이터:", illuminance_data)
# print("가로등 명령어:", command_result)

# 딕셔너리
# -----------------------------------------------------
# 주민등록 번호로 "생년월일"과 "성별" 추출하기
# 파이썬에서는 문자열을 자도으로 리스트로 간주한다
# info = "020518-3456789"
# birth=info[0:6]
# gender=info[7:8]
# ------------------------
# [문제 설명] 온라인 쇼핑몰의 서버 시스템에서 상품 목록 데이터를 마케팅 부서로 보내주었습니다. 하지만 시스템 오류로 인해 데이터가 정렬되지 않고 [상태, 상품명, 상태, 상품명...] 순서로 꼬여서 들어왔습니다.
# 또한, 데이터의 맨 앞과 맨 뒤에는 전송 과정에서 생긴 에러 코드("ERROR_START", "ERROR_END")가 포함되어 있습니다.

# 원본 데이터 (1차원 리스트)
raw_data = ["ERROR_START", "품절", "자전거", "판매중", "텐트", "품절", "캠핑의자", "판매중", "텀블러", "ERROR_END"]

clean_data = raw_data[1:-1]
products = clean_data[1::2]

print(products)

