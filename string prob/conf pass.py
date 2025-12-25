pass1 = input('enter password ')
pass2 = input('confirm password ')

if pass1 == pass2:
    print('yes they are matching')
else:
    if pass1.casefold() == pass2.casefold():
        print('please check for the case and try again')
    else:
        print('no they are not matching try again')


