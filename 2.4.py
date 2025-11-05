try:
    numerator = int(input("Enter numerator : "))
    denominator = int(input("Enter denominator : "))
    result = numerator/denominator
    print("Result :",result)
except ZeroDivisionError:
    print("ERROR: Numerator cannot divided by zero") 
except ValueError:
    print("Error: Enter valid integers")