# Question 1: Is there a number that can be divided by 7?
def has_lucky_number(nums):
  for x in nums:
    if x % 7 == 0:
      return True
  return False

print(has_lucky_number([3, 14, 5]))
print(has_lucky_number([3, 4, 5]))
