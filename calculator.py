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

print("select: 1) add 2) substract 3) multiply 4) divide 5) power ")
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
else:
    print("choose 1-4")
