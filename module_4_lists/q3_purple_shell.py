# Question 3: Swap the first and the last racer
def purple_shell(racers):
  racers[0], racers[-1] = racers[-1], racers[0]

racers = ["Mario", "Bowser", "Luigi"]
purple_shell(racers)
print(racers)
