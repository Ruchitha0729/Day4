d={'(':-1,'-':1,'+':1,'*':2,'/':2,'^':3}
s=input()
t=[]
r=""
for i in s:
    if i.isalnum():
        r+=i
    elif i=='(':
        t.append(i)
    elif i==')':
        while t and t[-1]!='(':
            r+=t.pop()
        if t and t[-1]=='(':
            t.pop()
    elif i in '-+/*^':
        while t and (d[t[-1]]>d[i] or (d[t[-1]]==d[i] )):
            r+=t.pop()
        t.append(i)
while t:
    r+=t.pop()
print(r)

            
