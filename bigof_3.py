a=int(input("Enter a number: "))
b=int(input("Enter second number: "))
c=int(input("Enter a third number: "))
if a>b and a>c:
    print(a,"is big")
elif b>a and b>c:
    print(b,"is big")
else:
    print(c,"is big")