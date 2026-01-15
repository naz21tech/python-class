#Comparison operators


# Logical operators

age = input("Enter your age?")
disabillity = input ("Do you have any disabilities? Write in small letters yes:")
age = int(age)
if (age >= 18 and age <= 35) or (disabillity =="yes" ):
    print("You qualify tp apply for this tender deal")
else :
    print("You do not qualify for this tender ")