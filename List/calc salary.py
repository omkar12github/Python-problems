work_hours = [int(x) for x in input('enter hours per day in entire week, separeted by space').split()]
wage = int(input('enter hourly wage'))

total = sum(work_hours)

salary = total * wage
print('salary is',salary)