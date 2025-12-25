import random  # you have to  import a module
n = random.randint(1,10) #in random we take randint which will have random numbers
guess = 50
while guess!=n:
    if guess <n:
        print ('it is smaller')
    elif guess > n:
        print('it is larger')
    else:
        print('correct guess')
        
       