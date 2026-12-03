# Problem Statement
# A fitness application stores the number of steps recorded by a user each day. 
# It wants to identify the longest period during which the daily step count increased strictly from one day to the next.

# Problem Description
# Given N daily step counts, find the longest contiguous strictly increasing segment. 
# Print its length and its starting and ending day numbers using 1-based indexing. 
# If multiple segments have the same maximum length, choose the one that starts earliest.
#  A segment of one day is valid.

# Input Format

# Line 1: Integer N, the number of days.
# Line 2: N space-separated integers representing daily step counts.

# Output Format

# Print exactly three lines:
# Longest Streak: <length>
# Start Day: <starting day>
# End Day: <ending day>

# Constraints
# 1 <= N <= 100,000
# 0 <= steps[i] <= 10,000,000
