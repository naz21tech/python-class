# To repeat a set of instructions
#while loop
x = 0
while(x<=5):
    print(x)
    x=x+1
#For loop
y=0
for y in range (0,11):
    print(y)
days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
for d in days:
    if d == 'Friday':
            print("Its Friday")
            break
    print(d)
for d in days:
    if d == 'Tuesday':
            continue
    print(d)