# Question 2: Fix the code (both loops used the same variable i)
def best_items(racers):
  winner_item_counts = {}
  for i in range(len(racers)):
    racer = racers[i]
    if racer["finish"] == 1:
      for item in racer["items"]:
        if item not in winner_item_counts:
          winner_item_counts[item] = 0
        winner_item_counts[item] += 1
    if racer["name"] is None:
      print("WARNING: Unknown name on iteration", i + 1)
  return winner_item_counts

racers = [
  {"name": "Peach", "items": ["green shell", "banana"], "finish": 3},
  {"name": "Bowser", "items": ["green shell"], "finish": 1},
  {"name": None, "items": ["red shell"], "finish": 1},
  {"name": "Toad", "items": ["green shell", "mushroom"], "finish": 1}
]
print(best_items(racers))
