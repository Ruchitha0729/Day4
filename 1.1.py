l=[5,2,3,4,1,5,6]
n=int(input())
x=l.index(n)
print(x)
for i in range(x,0,-1):
    if(i!=0):
        l[i]=l[i-1]
l[0]=n
print(l)
