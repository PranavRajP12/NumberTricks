
num=int(input("Enter a number "))

num2=num

digits=len(str(num))

res=0

while num>0:
    num1=num%10
    res=res*10+num1
    num//=10

if res==num2:
    print(num2,"is a palindrome number.")

else:
    print(num2,"is not a palindrome number.")

