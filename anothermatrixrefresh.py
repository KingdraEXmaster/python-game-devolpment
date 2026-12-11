rows=int(input("How many rows? "))
col=int(input("How many col? "))
l1=[]
for i in range(rows):
    inner=[]
    for j in range(col):
        e=int(input("Put tha numer here "))
        inner.append(e)
    l1.append(inner)

for i in range(rows):
    for j in range(col):
        print(l1[i][j],end=" ")
    print("\n")