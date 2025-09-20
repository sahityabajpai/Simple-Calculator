#Simple Calculator


a=float(input())
b=float(input())
c=input()
if c == "+":
    print(a+b)
if c == "-":
    print(a-b)
if c == "*":
    print(a*b)
if c == "/" and b != 0:
    print(a/b)
if c == "/" and b == 0:
    print( "Error: Divisor '0' is undefined")
if c == "%" and b != 0:
    print((a / b) * 100)
if c == "%" and b == 0:
    print( "Error: Divisor '0' is undefined")
if c == "^":
    print(a**b)
if a == 0 and b <= 0:
        print("Error: 0 cannot be raised to 0 or negative power.")