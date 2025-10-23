principal = float(input("Enter the principal amount:"))
Rate = float(input("Enter the rate of intrest:"))
Time = float(input("Enter the time in years:"))
compound_intrest = principal*((1+Rate/100)**Time)-principal
print("The compound intrest is :",compound_intrest)
