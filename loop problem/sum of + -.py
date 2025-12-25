num_of_nos = int(input('number of numbers'))
Psum = 0 #positive sum
Nsum = 0
count = 0 #for counting purpose
while count<= num_of_nos:
    n = int(input('enter a number'))
    if n >0:
        Psum =Psum +n #sum of positive number
    else:
        Nsum = Nsum + n
        count = count +1  #counting
        print('positive sum is',Psum)
        print('negative sum is',Nsum)