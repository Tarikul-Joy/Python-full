# Question 5: Did the guest arrive in the second half, but not last?
def fashionably_late(arrivals, name):
  x = arrivals.index(name)
  return x >= len(arrivals) / 2 and x != len(arrivals) - 1

guests = ["Adela", "Fleda", "Owen", "May", "Mona", "Gilbert", "Ford"]
print(fashionably_late(guests, "Mona"))
print(fashionably_late(guests, "Ford"))
