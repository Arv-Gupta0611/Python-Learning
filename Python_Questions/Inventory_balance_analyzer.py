# Problem Statement
# A store records stock changes where positive values represent received stock and negative values represent sold stock. 
# Calculate final stock, total received stock, and determine whether restocking is needed when final stock is below 20.
# Constraints
# Initial stock >= 0; stock changes are integers.
# Input Format
# Line 1: initial stock 
# Line 2: stock changes.
# Output Format
# Line 1: Final Stock: <value> 
# Line 2: Received: <value>, Restock: <Yes/No>

init_stock=int(input())
change=list(map(int,input().split()))
final_stock=init_stock
rec=0
restock="No"
for a in change:
    if(a>0):
        final_stock+=a
        rec+=a
    else:
        final_stock+=a
if(final_stock<20):
    restock="Yes"
print("Final Stock:",final_stock)
print("Received:",rec,",Restock:",restock)
    