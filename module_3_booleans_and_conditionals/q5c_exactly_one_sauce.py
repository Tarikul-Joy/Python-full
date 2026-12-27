# Question 5c: Does the customer want ketchup or mustard, but not both?
def exactly_one_sauce(ketchup, mustard, onion):
  return ketchup != mustard

print(exactly_one_sauce(True, False, False))
print(exactly_one_sauce(True, True, False))
