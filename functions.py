#1
def length():
    a = list(map(int,input("Enter list elements:").split()))
    return len(a)
print("Length of list is : ",length())

#2
def print_elements():
    b = list(map(int,input("Enter elements :").split()))
    print("The elements are : ",*b)
print_elements()

#3
def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)

num = int(input("Enter number: "))  
print("Factorial is:", fact(num))

#4
def usd_to_inr(usd):
    rate = 83.0
    inr = usd * rate
    return inr

usd_amount = float(input("Enter amount in USD: "))
print("Amount in INR:",usd_to_inr(usd_amount))