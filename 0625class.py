# class 클래스명 :
#   def __init__(self, a, b):
#     속성1 = a
#     속성2 = b
#
#   def 메서드1():
#     def 메서드2():
#
# 객체이름 = 클래스이름()
# ==========================================================================================================================================================================================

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

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 은행 계좌
# 클래스 객체 인스턴스
# 서울에 있는 우리집은 건물(객체:Object)이다.
# 서울에 있는 우리집은 '건축 설계도(Class)'의 인스턴스이다.
# 서울에 있는 우리집은 인스턴스이다.
#
# 클래스 - 설계도
#
# class ClassName:
#   # 생성자: 객체가 생성될 때 초기 속성(데이터)을 설정
#   def __init__(self, attribute1, attribute2):
#     self.attribute1 = attribute1
#     self.attribute2 = attribute2
#
#   # 메서드: 객체가 수행할 수 있는 동작(함수)을 정의
#   def method_name(self):
#     return f"속성값 확인: {self.attribute1}, {self.attribute2}"
#
#
# # 객체 생성 (인스턴스화)
# obj = ClassName("데이터1", "데이터2")
#
# # 메서드 호출 및 속성 접근
# print(obj.method_name())
# print(obj.attribute1)


# 은행 계좌
# class Bank:
#   no = 1
#   def __init__(self, name, balance):
#
#     self.no = Bank.no
#     Bank.no += 1
#     self.name = name
#     self.__balance = balance
#   #  거래 내역을 저장할 빈 리스트를 만들자
#     self.history = []
#
#   def add(self, money):
#     self.__balance += money
#     print(self.__balance)
#     self.history.append(f"입금: +{money}원")
#
#   def sub(self, money):
# #     잔액 부족에 대비하여야 한다
#     if self.__balance >= money:
#       self.__balance -= money
#       print(self.__balance)
#     else:
#       print("잔액이 부족합니다!!!")
#     self.history.append(f"출금: -{money}원")
#
#   def get_balance(self):
#     print(self.__balance)
#
#   def get_history(self):
#     for i in self.history[-3:]:
#       print(i)
#
# account1 = Bank("김철수", 10000)
# account1.add(15005000)
# account1.balance = 1000000
# account1.get_balance()
#
# print(account1.__balance)
#
# account2 = Bank("이영희", 20000)
# print(f"계좌번호: {account2.no}, 예금주: {account2.name}")
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 자동차를 생산하는 공장
# 설계도 이름 : Car
# 필수로 있어야하는 항목 : 모델명(model_name), 색상코드(color), 차대번호, 가속(speed_up), 감속(speed_down)
# 출력 항목 : 전체 생산 대수(총 합계)

# class Car:
#
#   total_production = 0
#   car_nu = 0
#
#   def __init__(self, model_name, color):
#     self.model_name = model_name
#     self.color = color
#     self.speed = 0
#     self.car_nu = Car.car_nu
#     Car.car_nu += 1
#     Car.total_production += 1
#     print(f"{self.model_name} 생산완료")
#
#   def set_speed_up(self, speed):
#     self.speed += speed
#
#   def set_speed_down(self, speed):
#     self.speed = max(0, self.speed - speed)
#
#   def __str__(self):
#     return f"[모델 : {self.model_name} | 색상 : {self.color} | 차대번호 : {self.car_nu} | 속도 : {self.speed}km/h]"
#
#
# car1 = Car("아이노닉", "블랙")
# car2 = Car("소나타", "화이트")
# car3 = Car("그랜져", "블랙")
#
# print(car1)
# print(car2)
# print(car3)
# print(f"총 생산대수는 {Car.total_production}대 입니다.")

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 원 circle: 너비와 둘래 출력하기
# import math
#
# class Circle:
#   def __init__(self,radius):
#     self.__radius=radius
#
#   def get_radius(self):
#     return self.__radius
#
#   def ser_radoius(self,radius):
#     self.__radius=radius
#
#   def get_area(self):
#     return math.pi*self.__radius**2
#
#   def get_perimeter(self):
#     return 2*math.pi*self.__radius
#
# c1 = Circle(5)
#
# print(c1.get_radius())
# print(c1.get_area())
#
# c1.ser_radoius(9)
#
# print(c1.get_radius())
# print(c1.get_area())
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 성적처리
# class Student:
#   def __init__(self, name, math, computer):
#     self.__name=name
#     self.__math=math
#     self.__computer=computer
#
#   def get_name(self):
#     return self.__name
#
#   def get_average(self):
#     return (self.__math+self.__computer)/2
#
# s1 = Student("김뽀삐", 100, 78)
#
# print(s1.get_average())
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 상속
# 평직원.대리.부장
# class 직원:
#   def __init__(self, name, emp_id, salary):
#     self.__name=name
#     self.__emp_id=emp_id
#     self.__salary=salary
#     self.positon = "직원"
#
# class 대리(직원):
#   def __init__(self, name, emp_id, salary):
#     super().__init__(name, emp_id, salary)
#     self.__positon = "대리"
#
# class 부장(대리):
#   def __init__(self, name, emp_id, salary):
#     super().__init__(name, emp_id, salary)
#     self.__positon = "부장"
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 상속 & 메서드(기능)
# 직원 관리 프로그램
#  급여 : 100 200 300
# 상여금 : 10 20 30
# 직원 클래스를 설계할 때 '상속'을 이용한다고 가정하여 공통점을 만드는 방식으로 만들자
# 대리는 직원을 상속 받고, 부장은 대리를 상속 받는다.

# class Employee:
#   def __init__(self,name, salary=100, bonus=10):
#     self.name=name
#     self.salary=salary
#     self.bonus=bonus
#
#   def get_info(self):
#     return f"{self.name} | 기본급 : {self.salary}만원 | 상여금 : {self.bonus}만원"
#
# class Assistant(Employee):
#   def __init__(self,name,salary=200, bonus=20):
#     super().__init__(name, salary, bonus)
#
# class Manager(Assistant):
#   def __init__(self,name,salary=300, bonus=30):
#     super().__init__(name, salary, bonus)
#
# staff = Employee('김뽀삐')
# ass=Assistant('김똥개')
# manager = Manager('박껄렁')
#
# print(staff.get_info())
# print(ass.get_info())
# print(manager.get_info())
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 1단계 : 부모 클래스 만들기(기초)
# 모든 동물에게는 이름(name)과 나이(age)가 있습니다.
# [지시사항]
# Animal 클래스를 만들고,
# introduce()라는 메서드를 정의하세요
# 이 메서드는 "저는 [이름]리고, [나이]살 입니다."를 출력 해야합니다.
#
# class Animal:
#   def __init__(self, name, age):
#     self.name=name
#     self.age=age
#
#   def get_introduce(self):
#     print(f"저는 {self.name}이고, {self.age}살 이다멍!.")
#
# a1 = Animal("김뽀삐", 1)
# a1.get_introduce()
#
# # 2단계:자식 클래스로 확장하기 (상속)
# # 강아지는 동물입니다. 하지만 강아지만의 특징인 '짖기'기능이 있습니다
# # 지시사항:Animal을 상속받는 Dog클래스를 만드시오
# # Dog 클래스 내부에 bark()메서드를 추가하여 "멍멍!!"을 출력하여 만드세요
# # super()를 사용하여 Animal의 생성자르르 호출하고 이름과 나이를 초기화하세요
#
# class Dog(Animal):
#   def __init__(self, name, age):
#     super().__init__(name, age)
#
#   def bark(self):
#     print("멍멍!!")
#
# d1 = Dog("멍멍이", 3)
# d1.get_introduce()
# d1.bark()
#
# class Cat(Animal):
#   def __init__(self, name, age):
#     super().__init__(name, age)
#
#   def get_introduce(self): #오버로딩- 여러개 만들기 / 오버 라이딩-덮어 씌우기
#     print(f"나는 {self.name}이고, {self.age}살 이다냥!.")
#
# c1= Cat("냥깡패",2)
# c1.get_introduce()

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# # 파이썬식 오버로딩 구현 예시
# class Calculator:
#     def add(self, a, b, c=0):  # 매개변수 개수에 따라 동작을 다르게 설정
#         return a + b + c
#
# calc = Calculator()
# print(calc.add(1, 2))    # 3
# print(calc.add(1, 2, 3)) # 6

# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 1단계: 설계와 부모 클래스 (기본 구축)
# 쇼핑몰에서 결제 수단은 여러 가지가 있지만, 공통적으로 '결제 금액'을 가집니다.
#   지시사항: Payment 클래스를 만드세요.
#   생성자에서 amount(금액)를 받아 저장하세요.
#   pay() 메서드를 만들고, 이 메서드는 호출될 때마다 "하위 클래스에서 기능을 구현하세요"라는 메시지를 출력하게 하세요.
#
# class Paument:
#   def __init__(self, name, amount):
#     self.name = name
#     self.amount = amount
#
#
#   def get_pay(self):
#     print(f"하위 클래스에서 기능을 구현하세요")
#
# # 2단계: 자식 클래스 만들기 (상속과 확장)
# # 이제 구체적인 결제 수단인 '신용카드'와 '현금' 클래스를 만듭니다.
# #   지시사항: CreditCard와 Cash 클래스를 만들고 Payment를 상속받으세요.
# #   각 클래스에서 pay() 메서드를 오버라이딩(재정의)하세요.
# #   CreditCard의 pay()는 "신용카드로 [금액]원을 결제합니다. (할부 가능)"을 출력합니다.
# #   Cash의 pay()는 "현금으로 [금액]원을 결제합니다. (현금 영수증 발급 가능)"을 출력합니다.
# #   super().__init__(amount)를 사용하여 부모의 금액 정보를 초기화하세요.
#
# class CreditCard(Paument):
#   def __init__(self, name, amount, installment):
#     super().__init__(name, amount)
#     self.installment = installment
#
#   def get_pay(self):
#     print(f"신용카드로 {self.amount}원을 결제합니다. || 할부 개월 :{self.installment}")
#
# class Cash(Paument):
#   def __init__(self, name, amount):
#     super().__init__(name, amount)
#
#   def get_pay(self):
#     print(f"현금으로 {self.amount}원을 결제합니다. (현금 영수증 발급 가능)")
#
# class Point(Paument):
#   def __init__(self, name, amount):
#     super().__init__(name, amount)
#
#   def get_pay(self):
#     print(f"포인트로 {self.amount}포인트를 사용합니다.")
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 가전 제품

# class Appliance:
#   def __init__(self,brand,model):
#     self.brand=brand
#     self.model=model
#
#   def power_on(self):
#     print(f'[{self.brand},{self.model}] 전원을 켭니다.')
#
# class Washingmachine(Appliance):
#   def power_on(self):
#     super().power_on()
#     print("세탁 모드를 준비합니다.")
#
#   def wadh(self):
#     print("빨래를 시작합니다. 세탁중...")
#
# class Refrigerator(Appliance):
#   def __init__(self,brand,model,temp):
#     super().__init__(brand, model)
#     self.temp=temp
#
#   def power_on(self):
#     print(f"[{self.brand} {self.model}] 전월을 켭니다. 설정온도 : {self.temp}")
#
# my_wa = Washingmachine("삼성", "드럼세탁기")
# my_fr = Refrigerator("LG","디오스", -18)
#
# my_wa.power_on()
# -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# 상속 시스템에서 부모의 역활: 자식이 만들고자 하는 내용의 큰틀을 제시하는 것이다

# class Figure:
#   def __init__(self, area, perimeter):
#     self.area = area
#     self.perimeter = perimeter
#
#   def get_area(self):
#     return self.area
#
#   def get_perimeter(self):
#     return self.perimeter
#
#
# class Circle(Figure):
#   def __init__(self, radius=10):
#     area = 3.14 * radius ** 2
#     perimeter = 2 * 3.14 * radius
#     super().__init__(area, perimeter)
#     self.radius = radius
#
#   def set_radius(self, radius):
#     self.radius = radius
#     self.area = 3.14 * radius ** 2
#     self.perimeter = 2 * 3.14 * radius
#
#   def get_radius(self):
#     return self.radius
#
#
# class Rectangle(Figure):
#   def __init__(self, width=10, height=10):
#     area = width * height
#     perimeter = 2 * width + 2 * height
#     super().__init__(area, perimeter)
#     self.width = width
#     self.height = height
#
#   def set_width(self, width):
#     self.width = width
#     self.area = width * self.height
#     self.perimeter = 2 * width + 2 * self.height
#
#   def set_height(self, height):
#     self.height = height
#     self.area = self.width * height
#     self.perimeter = 2 * self.width + 2 * height
#
#   def get_width(self):
#     return self.width
#
#   def get_height(self):
#     return self.height
# # -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

class Class:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def get_a(self):
    return self.a

  def get_b(self):
    return self.b

class ClassA(Class):
  def __init__(self, a, b, c):
    super().__init__(a, b)
    self.c = c

  def get_c(self):
    return self.c

class ClassB(Class):
  def __init__(self, a, b, d, e):
    super().__init__(a, b)
    self.d = d
    self.e = e

  def get_d(self):
    return self.d

  def get_e(self):
    return self.e



o1 = ClassA(1, 2, 3)
print(o1.get_a())
print(o1.get_c())

o2 = ClassB(7, 9, 11, 13)
print(o2.get_b())
print(o2.get_e())
