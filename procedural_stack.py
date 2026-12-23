coin_pile = []

def push(val):
    coin_pile.append(val)

def pop():
    val = coin_pile[-1]
    del coin_pile[-1]
    return val

for i in range(3,0,-1):
    push(i)

print(f"the amount of coins in the pile is {coin_pile}")

for i in range(3):
    print(pop())

# The weakness with procedural stacks is vulnerability for editing the list contents
# push and pop would also need another set of functions to operate another stack