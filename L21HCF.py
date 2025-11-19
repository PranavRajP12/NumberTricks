
num1=int(input("Enter a number "))
num2=int(input("Enter a number "))

num3=num1
num4=num2


if num1>num2:
    while num2:
        store=num2
        num2=num1%num2
        num1=store

    print("The HCF of",num3,"&",num4,"is",num1)

elif num2>num1:
    while num1:
        store=num1
        num1=num2%num1
        num2=store

    print("The HCF of",num3,"&",num4,"is",num2)
