top=-1
l=[0]*15
def push(n):
    global top
    top+=1
    l[top]=n
    print(l[top])
def pop():
    global top
    print(l[top])
    top-=1
def seek():
    print(l[top])
def ttop():
    print(top)
def display():
    for i in range(0,top+1):
        print(l[i])
def remove(n):
    global top
    x=l.index(n)
    for i in range(x,top):
        l[i]=l[i+1]
    l[top]=n
    pop()
np=int(input())
for i in range(np):
    a=input()
    if(a[0] in  '16'):
        x,y=map(int,a.split())
    else:
        x=int(a)
    match(x):
        case 1:
            push(y)
        case 2:
            pop()
        case 3:
            seek()
        case 4:
            ttop()
        case 5:
            display()
        case 6:
            remove(y)
    
    


    
