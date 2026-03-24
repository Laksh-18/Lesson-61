# Program to find the number of bits present in a number
# Functions taking our number as input
def numberofBits(n):
    # Count variabe set as 0
    count = 0
    # Right shift the number until it becomes 0
    while (n):
        count += 1
        n >>= 1
    return count
number = int(input("Enter a number: "))
print("Number of bits in", number, "is", numberofBits(number))