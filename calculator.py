import math
def add(x, y):
    answer = x + y
    return answer

def substract(x, y):
    answer = x - y
    return answer

def multiply(x, y):
    answer = x * y
    return answer

def divide(x, y):
    answer = x / y
    return answer

def power(x, y):
    answer = pow(x, y)
    return answer
def sqrt(x):
    answer = math.sqrt(x)
    return answer
def delta(a, b, c):
    answer = b**2 - 4*a*c
    if answer < 0:
        return "no real roots"
    if answer == 0:
        root = -b / (2*a)
        return f"one real root: {root}"
    if answer > 0:
        root1 = (-b + math.sqrt(answer)) / (2*a)
        root2 = (-b - math.sqrt(answer)) / (2*a)
        return f"two real roots: {root1} and {root2}"
    return answer
def log(x, y):
    answer = math.log(x, y)
    return answer
def sin(x):
    answer = math.sin(x)
    return answer
def cos(x):
    answer = math.cos(x)
    return answer
def tan(x):
    answer = math.tan(x)
    return answer
def ctg(x):
    answer = 1 / math.tan(x)
    return answer
print("select: 1) add 2) substract 3) multiply 4) divide 5) power 6) sqrt 7) delta 8) log 9) sin 10) cos 11) tan 12) ctg")
choice = int(input("Your choice: "))
if choice ==1:
    answer = add(int(input("give x: ")),int(input("give y: ")))
    print("Result:", answer)
elif choice ==2:
    answer = substract(int(input("give x: ")),int(input("give y: ")))
    print("Result:", answer)
elif choice ==3:
    answer =multiply(int(input("give x: ")),int(input("give y: ")))
    print("Result:", answer)
elif choice ==4:
    answer = divide(int(input("give x: ")),int(input("give y: ")))
    print("Result:", answer)
elif choice ==5:
    answer = power(int(input("give a number: ")),int(input("give power: ")))
    print("Result:", answer)
elif choice ==6:
    answer = sqrt(int(input("give a number: ")))
    print("Result:", answer)
elif choice ==7:
    answer = delta(int(input("give a: ")),int(input("give b: ")),int(input("give c: ")))
    print("Result:", answer)
elif choice ==8:
    answer = log(int(input("give x: ")),int(input("give base: ")))
    print("Result:", answer)
elif choice ==9:
    answer = sin(float(input("give angle in radians: ")))
    print("Result:", answer)
elif choice ==10:
    answer = cos(float(input("give angle in radians: ")))
    print("Result:", answer)
elif choice ==11:
    answer = tan(float(input("give angle in radians: ")))
    print("Result:", answer)
elif choice == 12:
    answer = ctg(float(input("give angle in radians: ")))
    print("Result:", answer)
else:
    print("choose 1-11")
