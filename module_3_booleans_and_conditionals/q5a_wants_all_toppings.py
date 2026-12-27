# Question 5a: Does the customer want all 3 toppings?
def wants_all_toppings(ketchup, mustard, onion):
  return ketchup and mustard and onion

print(wants_all_toppings(True, True, True))
print(wants_all_toppings(True, False, True))
