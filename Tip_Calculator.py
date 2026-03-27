print("Welcome to the tip Calculator")
bill=input("what's the total bill? $")
percentage=input("How much tip would you like o give? 10,12 or 15? %")
people=input("How many people to split the bill?")
amount=float(bill)*((float(percentage)/100)+1)/float(people)
print("each person should pay $"+str(round(amount,2)))


