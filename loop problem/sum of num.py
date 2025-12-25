num_of_nos =int(input('enter number of numbers'))
sum=0
count= 0 #for counting purpose
while count<num_of_nos: # while loop is work till the count is less than num_of_nos
    n= int(input('enter a number'))
    sum= sum+n
    count=count+1 #add 1 in the present count
    print('sum is', sum)