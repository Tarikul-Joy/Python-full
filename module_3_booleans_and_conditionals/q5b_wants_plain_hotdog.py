# Question 5b: Does the customer want no toppings?
def wants_plain_hotdog(ketchup, mustard, onion):
  return not ketchup and not mustard and not onion

print(wants_plain_hotdog(False, False, False))
print(wants_plain_hotdog(True, False, False))
