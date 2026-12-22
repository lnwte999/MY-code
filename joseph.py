import random
player = ['A', 'B', 'C', 'D', 'E', 'F','joseph', 'G', 'H', 'I', 'J','K', 'L','O', 'P','Z']
count=3
random.shuffle(player)
print(player)
index=0
while len(player) > 1:
        index = (index + count - 1) % len(player)
        print(f"The players are: {player.pop(index)}")
print(f"The winner is: {player[0]}")


