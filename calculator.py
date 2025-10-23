def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def product(a,b):
    return a*b
def div(a,b):
    if b!=0:
        return a/b
    else:
        return "cannot divide by zero"
while True:
    print("\n simple calculator")
    print("1.add\n")
    print("2.sub\n")
    print("3.product\n")
    print("4.div\n")
    print("5.exit\n")
    choice=input("enter your choice(1-5):")
    if choice=="5":
        print("exiting calculator")
        break

    num1=int(input("enter the number:"))
    num2=int(input("enter the number:"))

    if choice=="1":
        print("result:",add(num1,num2))
    elif choice=="2":
        print("result:",sub(num1,num2))
    elif choice=="3":
        print("result:",product(num1,num2))
    elif choice=="4":
        print("result:",div(num1,num2))
    else:
        print("invalid choice !try again")
    
