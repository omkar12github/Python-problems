a = int(input('enter initial term'))
d = int(input('enter common difference '))
n = int(input('enater number of terms'))

for t in range (a, a + n * d, d):
    print (t)
