# Question 3: Was the same meal served two days in a row?
def menu_is_boring(meals):
  for i in range(len(meals) - 1):
    if meals[i] == meals[i + 1]:
      return True
  return False

print(menu_is_boring(["Egg", "Spam", "Spam"]))
print(menu_is_boring(["Spam", "Egg", "Spam"]))
