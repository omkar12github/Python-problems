cardno = input('card number ')

lastdigits = cardno[15::] #we use slicing

four = '*' * 4 + ' ' #repetation operation

dispno = four * 3 + lastdigits

print(dispno)