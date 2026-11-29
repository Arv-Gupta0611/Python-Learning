# Problem Statement
# For marks, assign A for 90+, B for 75–89, C for 60–74, D for 40–59 and F below 40. 
# Count each grade and identify the most common grade.
# Constraints
# If multiple grades have the same highest frequency, choose the grade that appears first in the order A, B, C, D, F.
# 1 <= n <= 100; 0 <= marks <= 100.
# Input Format
# Line 1: n 
# Line 2: marks.
# Output Format
# Line 1: A <count> B <count> C <count> D <count> F <count> 
# Line 2: Most Common: <grade>
n=int(input())
marks=list(map(int,input().split()))
A=0
B=0
C=0
D=0
F=0
for a in marks:
    if(a>=90):
        A+=1
    elif(75<=a<90):
        B+=1
    elif(60<=a<75):
        C+=1
    elif(40<=a<60):
        D+=1
    elif(a<40):
        F+=1
counts={"A":A,"B":B,"C":C,"D":D,"F":F}
maixim=max(A,B,C,D,F)
for key, val in counts.items():
    if val == maixim:
        common=key
        break
print(f"A {A} B {B} C {C} D {D} F {F}")
print("Most common:",key)

# n = int(input())
# marks = list(map(int, input().split()))

# counts = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}

# for mark in marks:
#     if mark >= 90:
#         counts["A"] += 1
#     elif mark >= 75:
#         counts["B"] += 1
#     elif mark >= 60:
#         counts["C"] += 1
#     elif mark >= 40:
#         counts["D"] += 1
#     else:
#         counts["F"] += 1

# maximum = max(counts.values())

# common = [key for key, value in counts.items() if value == maximum]

# print(" ".join(f"{key} {value}" for key, value in counts.items()))
# print("Most common:", ", ".join(common))