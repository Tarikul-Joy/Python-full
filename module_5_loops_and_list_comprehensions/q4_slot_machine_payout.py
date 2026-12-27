# Question 4: Find the average profit of the slot machine
import random

# Kaggle already has this function
def play_slot_machine():
  r = random.random()
  if r < 0.005:
    return 100
  elif r < 0.05:
    return 5
  elif r < 0.25:
    return 1.5
  else:
    return 0

def estimate_average_slot_payout(n_runs):
  total = 0
  for x in range(n_runs):
    total += play_slot_machine() - 1
  return total / n_runs

print(estimate_average_slot_payout(1000000)) # close to 0.025
