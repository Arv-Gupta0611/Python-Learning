n=int(input("enter: "))
l=[]
for i in range(n):
    ik=tuple(map(int,input().split()))
    l.append(ik)
distances=[]
for a in range(n-1):
    x1,y1=l[a]
    x2,y2=l[a+1]
    x2_x1=x2-x1
    y2_y1=y2-y1
    if(x2_x1<0):
        x2_x1=x2_x1*(-1)
    if(y2_y1<0):
        y2_y1=y2_y1*(-1)
    dis=x2_x1+y2_y1
    distances.append(dis)
print(sum(distances))
print(max(distances))
print(distances.index(max(distances)))