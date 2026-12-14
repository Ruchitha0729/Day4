l=[5,9,7,2,6,4,10,11]
p=int(input())
n=len(l)
k=l[p]
for i in range(n-1,p,-1):
    l[i]=l[i-1]
l[p]=k
print(l)
    
