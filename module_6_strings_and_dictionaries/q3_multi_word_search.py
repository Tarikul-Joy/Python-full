# Question 3: Find which documents have each keyword
def word_search(doc_list, keyword):
  result = []
  for i in range(len(doc_list)):
    text = doc_list[i].lower()
    text = text.replace(".", "")
    text = text.replace(",", "")
    words = text.split()
    if keyword.lower() in words:
      result.append(i)
  return result

def multi_word_search(doc_list, keywords):
  mydict = {}
  for x in keywords:
    mydict[x] = word_search(doc_list, x)
  return mydict

doc_list = ["The Learn Python Challenge Casino.", "They bought a car and a casino", "Casinoville"]
keywords = ["casino", "they"]
print(multi_word_search(doc_list, keywords))
