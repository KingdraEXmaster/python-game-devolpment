rows=int(input("How many rows do you want in your matrix? "))
col=int(input("What baout how many colums? "))
l1=[]
l2=[]
for i in range(rows):
    inner=[]
    for j in range(col):
        e=int(input("Okay number goes here good sir "))
        inner.append(e)
    l1.append(inner)

for i in range(rows):
    for j in range(col):
        print(l1[i][j], end=" ")
    print("\n")

square=int(input("How many rows/coulums you want good sir? "))
for i in range(square):
    inner1=[]
    for j in range(square):
        f=(int(input("Yeah number ges here ")))
        inner1.append(f)
    l2.append(inner1)

for i in range(square):
    print(l2[i][i])