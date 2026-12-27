# Question 1: Add a title and a y label, and start the y-axis at 0
# First run this in the terminal: pip install matplotlib
import random
import matplotlib.pyplot as plt

def prettify_graph(graph):
  graph.set_title("Results of 500 slot machine pulls")
  graph.set_ylim(bottom = 0)
  graph.set_ylabel("Balance")
  graph.yaxis.set_major_formatter("${x:.0f}") # Bonus: show $200, not 200

# Kaggle already has the data below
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

random.seed(50)
balance = 200
balances = []
for x in range(500):
  balance = balance - 1 + play_slot_machine()
  balances.append(balance)

graph = plt.subplot()
graph.plot(balances)
prettify_graph(graph)
plt.show()
