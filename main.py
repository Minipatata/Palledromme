word_user=str(input("Please, enter any desired word that you want to test:"))
reversed_word=word_user[::-1]
if word_user==reversed_word:
    print("Your word is a pallendronne")
else:
    print("Your word is not a pallendronne")