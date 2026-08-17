import re

def clean_text(unclean):
    text = unclean.lower()
    clean_text1 = text.replace(" ", "")
    clean_text = re.sub(r"[^\w\s]", "", clean_text1)
    rev = clean_text[::-1]
    return rev, clean_text
    
pure = input("masukkan kata apa saja: ")
text2, text1 = clean_text(pure)
print(text1)
print(text2)

if text1 == text2:
    print(f"{pure} merupakan teks palindrom")
else:
    print(f"{pure} bukan teks palindrom")

