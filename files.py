#create a file and assigning a mode 
myfile = open('myfile.txt', 'w')

#printing file name 
print('Name:', myfile.name)
#checking if file is closed 
print('Is closed', myfile.closed)
#checking the mode of the file 
print('Mode', myfile.mode)

#writing to file
myfile.write('It is Monday, it is going to be a hectic day\n')
myfile.write("Monday motivation: Don't stress Friday is coming tommorow")
#closing file
myfile.close()
print('Is closed', myfile.closed)
#open file
myfile = open('myfile.txt', 'a')
myfile.write('\nKeep going my child')
myfile.closed

#Read from file 
myfile = open('myfile.txt', 'r+')
text = myfile.read(100)
print('File content\n', text)