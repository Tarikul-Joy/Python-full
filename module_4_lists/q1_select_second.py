# Question 1: Return the second item, or None if there is no second item
def select_second(L):
  if len(L) < 2:
    return None
  else:
    return L[1]

print(select_second(["apple", "banana", "cherry"]))
print(select_second(["apple"]))
