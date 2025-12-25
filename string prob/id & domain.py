emailid = input('enter email id ')

atrate = emailid.find('@') #find is used to determine the idex of @
print(atrate)

print('user id:',emailid[:atrate])
print('domain name:',emailid[atrate + 1::])