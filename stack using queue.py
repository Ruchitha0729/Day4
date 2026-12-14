q=[]
def enqueue(n):
    q.append(n)
    for i in range(len(q)-1):
        q.append(q.pop(0))
def dequeue():
    print(q.pop(0))
def display():
    for i in range(len(q)):
        print(q[i],end=" ")
np=int(input())
for i in range(np):
    a=input()
    if(a[0]=="1"):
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
    
    
