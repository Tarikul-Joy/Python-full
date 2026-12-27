# Question 2: Check if each number in the list is greater than thresh
def elementwise_greater_than(L, thresh):
  newlist = []
  for x in L:
    newlist.append(x > thresh)
  return newlist

print(elementwise_greater_than([1, 2, 3, 4], 2))
