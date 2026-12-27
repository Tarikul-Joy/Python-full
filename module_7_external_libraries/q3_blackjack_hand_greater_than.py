# Question 3: Does hand_1 beat hand_2 in blackjack?
def hand_total(hand):
  total = 0
  for x in hand:
    if x == "A":
      total += 1
    elif x == "J" or x == "Q" or x == "K":
      total += 10
    else:
      total += int(x)
  # Count one ace as 11 if the total stays 21 or less
  if "A" in hand and total + 10 <= 21:
    total += 10
  return total

def blackjack_hand_greater_than(hand_1, hand_2):
  total_1 = hand_total(hand_1)
  total_2 = hand_total(hand_2)
  if total_1 > 21:
    return False
  elif total_2 > 21:
    return True
  else:
    return total_1 > total_2

print(blackjack_hand_greater_than(["K"], ["3", "4"]))
print(blackjack_hand_greater_than(["K"], ["10"]))
print(blackjack_hand_greater_than(["K", "K", "2"], ["3"]))
