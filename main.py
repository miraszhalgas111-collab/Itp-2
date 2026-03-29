name = input()
age = int(input())
print("Hello!, ", name, "You are", age, "years old")


n1 = int(input())
n2 = int(input())
print(n1 + n2)
print(n2 - n1)
print(n1 * n2)


C = int(input())
F = C * 9/5 + 32
print(F)


a = int(input())
b = int(input())
a , b = b , a
print( a , b )


a = int(input())
if a % 2 == 0:
    print("even")
else:
    print("odd")


a = int(input())
if 0 <= a <= 12:
    print("Child")
elif 13 <= a <= 17:
    print("Teenager")
elif a >= 18:
    print("Adult")
else:
    print("Error")


a1 = int(input())
b1 = int(input())
c1 = int(input())
if a1 >= b1 and a1 >= c1:
    print(a1)
elif b1 >= a1 and b1 >= c1:
    print(b1)
else:
    print(c1)


a = int(input())
b = int(input())
c = input()
if c == "+":
    print(a + b)
elif c == "-":
    print(a - b)
elif c == "*":
    print(a * b)
elif c == "/":
    print(a / b)
else:
    print("Error")


year = int(input("Enter a year: "))
if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap year")
        else:
            print("Not a leap year")
    else:
        print("Leap year")
else:
    print("Not a leap year")

point = int(input("point:" ))
if 90 <= point <= 100:
    print("A")
elif 75 <= point <= 89:
    print("B")
elif 50 <= point <= 74:
    print("C")
elif point < 50 :
    print("F")


balance = 1000
w = float(input())
if balance >= w:
    balance = balance - w
    print("deduct")
else:
    print("Error")


login = input()
password = input()
if login == "admin":
    if password == "1234":
        print("correct")
else:
    print("errrrrrror")

a = int(input())
if a >= 10000:
    a = a * 0.1
    print(a)
elif a >= 5000:
    a = a * 0.5
    print(a)
else:
    print(a)


# Task 14.
side1 = float(input("Enter first side: "))
side2 = float(input("Enter second side: "))
side3 = float(input("Enter third side: "))

if side1 + side2 > side3 and side1 + side3 > side2 and side2 + side3 > side1:
    print("Triangle exists")

    if side1 == side2 == side3:
        print("Type: equilateral")
    elif side1 == side2 or side1 == side3 or side2 == side3:
        print("Type: isosceles")
    else:
        print("Type: scalene")
else:
    print("Triangle does not exist")


# Task 15.
color = input("Enter traffic light color: ")

if color == "red":
    print("Stop")
elif color == "yellow":
    print("Wait")
elif color == "green":
    print("Go")
else:
    print("Invalid color")


# Task 16.
number = int(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

if number % 2 == 0:
    print("Even")
else:
    print("Odd")

if 1 <= number <= 100:
    print("Within range 1-100")
else:
    print("Access blocked")


# Task 25.
print("Menu:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Exit")

choice = input("Enter your choice: ")

if choice == "1":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", num1 + num2)
elif choice == "2":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", num1 - num2)
elif choice == "3":
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    print("Result:", num1 * num2)
elif choice == "4":
    print("Exit")
else:
    print("Invalid choice")


import random

num = random.randint(1, 100)


while True:
    a = int(input("san:"))
    if a == num:
        break
    elif num <= a <= 100:
        print(" san ulken")
    elif 0 <= a <= num:
        print("san kishi")
    else:
        print("san zhok")
