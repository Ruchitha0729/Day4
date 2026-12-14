l=[5,6,7,11,8,9,10,17]
n=len(l)
k=l[0]
for i in range(n):
    if(i!=n-1):
        l[i]=l[i+1]
    else:
        l[i]=k
print(l)
