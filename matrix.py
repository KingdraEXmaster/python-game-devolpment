l1=[[5,9,7],[8,4,3],[1,2,6]]
print(l1)
print(len(l1))
print("Border")
print(len(l1[0]))
print(len(l1[2]))
print("Border 2")
for i in range(0,len(l1),1):
    for j in range(0,len(l1[0]),1):
        print(l1[i][j],end=" ")
    print("\n")