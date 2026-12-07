num = int(input("Enter the number you would like to mulitply(NO 0): "))
exp = int(input("Enter the exponent  , the amount of times the number you have selected is multiplied): "))
result = 1

for i in range(1, exp+1):
    result = result*num
    print("Step", i, "result = ", result)
print("\nAnswer: ", num, "to the power of ", exp, "=", result)