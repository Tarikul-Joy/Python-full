# Question 2: Find which documents have the keyword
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

doc_list = ["The Learn Python Challenge Casino.", "They bought a car", "Casinoville"]
print(word_search(doc_list, "casino"))
