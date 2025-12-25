num_of_nos = int(input('enter number of numbers ')) # how many number of times you want to enter numbers
count = 0
max = int(input('enter a number '))
while count <= num_of_nos -1:
    n = int(input('enter a number'))
    if n > max: #if user have entered a number which is greater than max then take max = n
        max = n
        count = count +1
        print('max number is',max)