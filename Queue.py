rear=-1
front=0
l=[0]*15
def enqueue(n):
    global rear
    rear+=1
    l[rear]=n
    print(l[rear])
def dequeue():
    global front
    print(l[front])
    front+=1
def mrear():
    print(rear)
def mfront():
    print(front)
def display():
    for i in range(front,rear+1):
        print(l[i])
def remove(n):
    global front
    x=l.index(n)
    if(x>=front and x<=rear):
        for i in range(x,0,-1):
            l[i]=l[i-1]
        l[front]=n
        dequeue()
    else:
        print("element not found")
np=int(input())
for i in range(np):
    a=input()
    if(a[0] in  '14'):
        x,y=map(int,a.split())
    else:
        x=int(a)
    match(x):
        case 1:
            enqueue(y)
        case 2:
            dequeue()
        case 3:
            display()
        case 4:
            remove(y)
        case 5:
            mrear()
        case 6:
            mfront()
    
    


    
