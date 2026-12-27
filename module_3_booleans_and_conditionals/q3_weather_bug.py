# Question 3: Find values that give the wrong answer
def prepared_for_weather(have_umbrella, rain_level, have_hood, is_workday):
  return have_umbrella or rain_level < 5 and have_hood or not rain_level > 0 and is_workday

have_umbrella = False
rain_level = 0.0
have_hood = False
is_workday = False

actual = prepared_for_weather(have_umbrella, rain_level, have_hood, is_workday)
print(actual) # False, but it should be True because there is no rain
