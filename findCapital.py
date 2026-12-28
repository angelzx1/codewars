def capitals(word):
    return [i for i, c in enumerate(word) if c.isupper()]

print(capitals("BrAZiL"))  # saida : [0, 2, 3, 5]


def capitals2(word2):
  indices = []
  for i in range(len(word2)):
    if word2[i].isupper():
      indice.append(i)
    
    return indice

print(capitals2(cHiLE) # saida: [1, 3, 4]
