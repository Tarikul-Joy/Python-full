# Question 6: Does the customer want exactly one topping?
def exactly_one_topping(ketchup, mustard, onion):
  return int(ketchup) + int(mustard) + int(onion) == 1

print(exactly_one_topping(True, False, False))
print(exactly_one_topping(True, True, False))
