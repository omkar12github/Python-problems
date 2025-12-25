birthdays = {
    'sachin': '01/04/2001',
    'saurabh': '4/1/2000',
    'munu': '5/1/1999',
    'ritesh': '9/9/2001'
}

name = input('enter name')

if name in birthdays:
    print('mr. /mrs. {} was born on {}'.format(name, birthdays[name]))
else:
    print('sorry, we do not have the birthday information for {}'.format(name))
    add = input('do you want to add it? (yes/no)')
    if add.lower() == 'yes':
        date = input('enter the date of birth: ')
        birthdays[name] = date
        print('birthday information added successfully')
    else:
        print('ok, bye!')
          
 
 
 