# Problem Statement
# Given a string, count consecutive groups of identical characters and find the largest group length. 
# For example, aaabbcaa has four groups.
# Constraints
# String length >= 1; lowercase letters only.
# Input Format
# One line containing the string.
# Output Format
# Line 1: Groups: <count> 
# Line 2: Largest Group: <length>
# Test Case 1
# Input
# aaabbcaa
# Output
# Groups: 4 
# Largest Group: 3

charac=input()
counts={}
maxim=0
freq=""
for ch in charac:
    counts[ch]=counts.get(ch,0)+1
for key,val in counts.items():
    if(val>maxim):
        maxim=val
        freq=key
print("Groups:",len(counts))
print("Largest Group:",freq)
