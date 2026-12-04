n=int(input())
l=list(map(str,input().split()))

streak=[]
count=0
for i in l:
    if i=='F':
        count+=1
    else:
        streak.append(count)
        count=0
if(count>0):
    streak.append(count)
# print(streak)
print("Longest Streak:",max(streak))
if(max(streak)>=5):
    print("Eligible Yes")
else:
    print("Eligible No")