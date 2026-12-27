# Question 1: Return 1 if positive, -1 if negative, 0 if zero
def sign(x):
  if x > 0:
    return 1
  elif x < 0:
    return -1
  else:
    return 0

print(sign(10))
print(sign(-10))
print(sign(0))
