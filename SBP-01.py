#User will input (3ages).Find the oldest one 
a1=int(input("Enter the age 1: "))
a2=int(input("Enter the age 2: "))
a3=int(input("Enter the age 3: "))
if a1>a2 and a1>a3: 
    print("Age 1 is the oldest")
elif a2>a1 and a2>a3:
    print("Age 2 is the oldest")
else:
    print("Age 3 is the oldest")
