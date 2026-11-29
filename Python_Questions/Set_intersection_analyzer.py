# Problem Statement
# Two departments provide lists of employees attending training. 
# Find how many employees are common to both departments and how many employees attend from only one department.
# Constraints
# Each list contains unique employee IDs.
# Input Format
# Line 1: n m 
# Line 2: first list 
# Line 3: second list.
# Output Format
# Line 1: Common Employees: <count> 
# Line 2: Only One Department: <count>

n,m=map(int,input().split())
first=set(map(int,input().split()))
second=set(map(int,input().split()))
print("Common Employeea:",len(first&second))
print("Only One Department:",len(first^second))

