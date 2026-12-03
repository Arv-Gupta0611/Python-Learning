brackets=input()
l=[]
ans=""
flag=False
for i in brackets:
    if i in"[{(":
        l.append(i)
    else:
       if(len(l)==0):
           ans="No" 
           flag=True
           break
       else:
           last_open=l.pop()
           if i==")" and last_open!="(":
               ans="No"
               break
           elif i=="}" and last_open!="{":
               ans="No"
               break
           elif i=="]" and last_open!="[":
               ans="No"
               break
if flag or len(l) != 0:
    print("No")
else:
    print("Yes")