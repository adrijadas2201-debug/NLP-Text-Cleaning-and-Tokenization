import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string

Sentence="Hello Everyone! This is my first NLP assignemnt."
print(f"Original Sentence : {Sentence}")

#Convert the text into lowercase.

textlower=Sentence.lower()
print(f'\nText converted into lowercase: {textlower}')


#It removes the punctuations from the text

nopunctuate=textlower.translate(str.maketrans("","",string.punctuation))
print(f"\nText after removing punctiuations : {nopunctuate}")


#Splits text into smaller parts called tokens

tokentext=word_tokenize(nopunctuate)
print(f'\nTokens : {tokentext}')


#Removes stopwords

stopwords=set(stopwords.words("english"))
filteredtokens=[]
for word in tokentext:
    if word not in stopwords:
        filteredtokens.append(word)
print(f'\nFiltered token after removing stopwords: {filteredtokens}\n')                