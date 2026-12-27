# Question 1: Is the zip code exactly 5 digits?
def is_valid_zip(zip_code):
  return len(zip_code) == 5 and zip_code.isdigit()

print(is_valid_zip("12345"))
print(is_valid_zip("1234x"))
