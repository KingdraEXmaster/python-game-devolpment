m1=[[5,9],[7,2]]
m2=[[9,3],[5,9]]
addresult=[[0,0],[0,0]]
subresult=[[0,0],[0,0]]
for i in range(2):
    for j in range(2):
        addresult[i][j]=m1[i][j]+m2[i][j]
        subresult[i][j]=m1[i][j]-m2[i][j]

for i in range(2):
    for j in range(2):
        print(addresult[i][j],end=" ")
    print("\n")

for i in range(2):
    for j in range(2):
        print(subresult[i][j], end=" ")
    print("\n")