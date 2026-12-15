# BookBot

A [Boot.dev](https://www.boot.dev/) Python exercise in reading a text file, counting words and sorting character frequencies. It uses only the standard library.

## Run

From the repository root, pass the path to one UTF-8 text file:

```sh
python main.py books/frankenstein.txt
```

With the bundled copy the output starts with:

```text
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 75767 total words
--------- Character Count -------
```

[stats.py](stats.py) splits on whitespace to count words. It lowercases the text before counting characters, including spaces, punctuation and line breaks. In this edition the lowercase count for `e` is 44,538. Other editions may include different front matter.

[main.py](main.py) reads the whole file into memory and prints the report. Try another text from [books](books/) to compare distributions.
