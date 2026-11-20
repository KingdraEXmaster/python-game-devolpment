row=int(input("How many rows do you want in your matrix "))
col=int(input("How many coluoms do you want in your matrix "))
l1=[]
for i in range(0,row,1):
    inner=[]
    for j in range(0,col,1):
        e=int(input("Write a number "))
        inner.append(e)
    l1.append(inner)

for i in range(0,row,1):
    for j in range(0,col,1):
        print(l1[i][j], end=" ")
    print("\n")