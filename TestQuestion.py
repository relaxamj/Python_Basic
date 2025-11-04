sp = 100
pp = 60

# Checking for profit or loss
if sp > pp:
    profit = sp - pp
    print("Profit of", profit)
elif pp > sp:
    loss = pp - sp
    print("Loss of", loss)
else:
    print("No Profit, No Loss")