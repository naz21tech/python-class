# Write to the file
bullet_points = [
    "Playing and watching soccer",
    "Drawing and art",
    "Reading Novels",
    "Watching Series and Movies"
  
]
with open("myHobbies.txt", "w") as file:
    for i, point in enumerate(bullet_points, start=1) :
        file.write(f"{i}. {point.strip()}\n")
# Read and display in point form
with open('myHobbies.txt', 'r') as file:
    lines = file.readlines()
for i, line in enumerate(lines, start=1):
    print(f"{i}. {line.strip()}")