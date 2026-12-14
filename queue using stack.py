s1=[]
s2=[]
def push(n):
    if(len(s1)==0):
        s1.append(n)
    else:
        for i in range(len(s1)-1,-1,-1):
            s2.append(s1.pop(i))
        s1.append(n)
        for i in range(len(s2)-1,-1,-1):
            s1.append(s2.pop(i))
def pop():
    print(s1.pop(len(s1)-1))
def display():
    for i in range(len(s1)-1,-1,-1):
        print(s1[i],end=' ')
np=int(input())
for i in range(np):
    a=input()
    if(a[0]=="1"):
        x,y=map(int,a.split())
    else:
        x=int(a)
    match(x):
        case 1:
            push(y)
        case 2:
            pop()
        case 3:
            display()
