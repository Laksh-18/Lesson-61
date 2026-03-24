# Progran to check if the user entered number is odd or even using only bitwise operator
# Returns true if n is even, else odd
def isEvenOdd(n):
    # XOR with 1 eqauld n+1
    if (n ^ 1) == n + 1:
        return "Even"
    else:
        return "Odd"
    
number = int(input("Enter a number: "))
if isEvenOdd(number) == "Even":
    print("The number is even")
else:
    print("The number is odd")