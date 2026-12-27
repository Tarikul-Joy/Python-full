# Question 2: Return the captain (second name) of the last team
def losing_team_captain(teams):
  return teams[-1][1]

teams = [["Paul", "John", "Ringo"], ["Jen", "Jamie", "Alex"]]
print(losing_team_captain(teams))
