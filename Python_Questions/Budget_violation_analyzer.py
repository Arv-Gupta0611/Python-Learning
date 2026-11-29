# Problem Statement
# A project has a budget limit. Count individual expenses that exceed 20% of the budget and determine whether total expense exceeds the budget.
# Constraints
# Budget > 0; expenses are non-negative.
# Input Format
# Line 1: budget 
# Line 2: expenses.
# Output Format
# Line 1: Total Expense: <value> 
# Line 2: Violations: <count>, Over Budget: <Yes/No>
# Test Case 1
# Input
# 10000 
# 1000 2500 3000 500 500
# Output
# Total Expense: 7500 
# Violations: 2, Over Budget: No

budget=int(input())
exp=list(map(int,input().split()))
total=sum(exp)
over="No"
if(total>budget):
    over="Yes"
count=0
limit=0.20*budget
for a in exp:
    if(a>limit):
        count+=1
print("Total Expense:",total)
print("violations:",count," ,Over Budget:",over)
