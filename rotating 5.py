l=[5,6,7,11,8,9,10,17]
m=int(input())
n=len(l)
for  j in  range(m):
    k=l[-1]
    for i in range(n-1,0,-1):
        if i!=0:
            l[i]=l[i-1]
    l[0]=k
print(l)
