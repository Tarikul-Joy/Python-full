# Question 3: Add an optional argument for the number of friends
def to_smash(total_candies, n_friends = 3):
  return total_candies % n_friends

print(to_smash(91))
print(to_smash(91, 4))
