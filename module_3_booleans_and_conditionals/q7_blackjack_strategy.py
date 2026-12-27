# Question 7: Should the blackjack player take another card?
def should_hit(dealer_total, player_total, player_low_aces, player_high_aces):
  if player_total <= 11:
    return True
  elif player_high_aces > 0 and player_total <= 17:
    return True
  elif dealer_total >= 7 and player_total <= 16:
    return True
  else:
    return False

print(should_hit(10, 15, 0, 0))
print(should_hit(5, 15, 0, 0))
