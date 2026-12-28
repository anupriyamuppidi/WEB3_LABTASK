from chain import *

# Step A: edit the amount
chain[1]["transactions"][0]["amount"] = 500
print("A:", validate(chain))

# Step B: recalculate the hash without mining
chain[1]["hash"] = block_hash(chain[1])
print("B:", validate(chain))

# Step C: mine block 1 again
chain[1] = mine(1, chain[1]["transactions"], chain[0]["hash"])
print("C:", validate(chain))

# Step D: mine block 2 again
chain[2] = mine(2, chain[2]["transactions"], chain[1]["hash"])
print("D:", validate(chain))
print(balances(chain))
