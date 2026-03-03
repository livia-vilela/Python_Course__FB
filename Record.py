file = open('file.txt', 'w')

file.write('Python Course \n')
file.write('Practical Class')
file.close()


# Reading the text file

reading = open('file.txt', 'r')
print(reading.read())
reading.close()