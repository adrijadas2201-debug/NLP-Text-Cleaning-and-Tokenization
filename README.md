# NLP Assignment 1 - Text Cleaning and Tokenization


## Objective

The objective of this assignment is to understand and implement basic text preprocessing techniques used in Natural Language Processing (NLP).



## What is NLP?

Natural Language Processing (NLP) is a field of Artificial Intelligence that enables computers to understand and process human language.



## Tasks Performed

* Converted text to lowercase
* Removed punctuation
* Tokenized text into words
* Removed stopwords



## Tools and Libraries Used

* Python
* NLTK (Natural Language Toolkit)
* string module



## Approach

### 1. Lowercasing

Converted all text into lowercase to ensure uniformity.

### 2. Removing Punctuation

Used `string.punctuation` ,`str.maketrans()` and `str.translate()` to remove special characters.

### 3. Tokenization

Used `word_tokenize()` to split text into individual words.

### 4. Stopword Removal

Used `stopwords.words('english')` to remove common words.



## Results

### Input

Hello Everyone! This is my first NLP assignemnt.

### Output

Lowercase:
hello everyone! this is my first nlp assignemnt.

Without Punctuation:
hello everyone this is my first nlp assignemnt

Tokens:
['hello', 'everyone', 'this', 'is', 'my', 'first', 'nlp', 'assignemnt']

Final Output (Stopwords Removed):
['hello', 'everyone', 'first', 'nlp', 'assignemnt']



## Difficulties Faced

* Understanding how `str.maketrans()` and `translate()` work
* Errors due to missing NLTK datasets such as `punkt` and `stopwords`
* Confusion between list and set usage
* Running Python code in the wrong environment



## Resolutions of Difficulties

* Practiced Python string functions and examples
* Installed required datasets using `nltk.download()`
* Used `set()` for faster lookup operations
* Executed code using Python interpreter or Visual Studio Code



## Learnings

* Learned how to clean and preprocess text data
* Understood tokenization and stopword removal
* Gained hands-on experience with NLTK
* Learned importance of preprocessing in NLP



## Setup and Installation

### 1. Install Python

Check Python installation:

```
python --version
```



### 2. Clone Repository

```
git clone https://github.com/your-username/nlp-assignment.git
cd nlp-assignment
```



### 3. Install Dependencies

```
pip install nltk
```



### 4. Download NLTK Data

Run once in Python:

```
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```



## How to Run

```
python main.py
```


## Notes

* Make sure NLTK data is downloaded before running
* Run code inside a Python environment
* You can modify input text to test different outputs



## Conclusion

This assignment helped build a strong foundation in text preprocessing techniques such as tokenization and stopword removal, which are essential for Natural Language Processing tasks.


