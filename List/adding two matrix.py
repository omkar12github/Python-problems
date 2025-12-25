l1 =[[1,2,3,4], [1,2,3,4],[1,2,3,4]]
l2 =[[5,6,7,8] , [5,6,7,8],[5,6,7,8]]

l3 =[]

for i in range(3):
    row = []
    for j in range(4):
        row.append(l1[i][j] + l2[i][j])
    l3.append(row)

