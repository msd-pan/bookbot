# BookBot

A CLI tool that analyzes text files, reporting word counts and character frequency statistics.

Built as part of the [Boot.dev](https://www.boot.dev) Backend Developer Path.

## How to Run

```bash
python3 main.py <path_to_book>
```

Example:

```bash
python3 main.py books/frankenstein.txt
```

## Sample Output

```
============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------
Found 77986 total words
--------- Character Count -------
e: 46043
t: 30365
a: 26743
o: 25225
...
============= END ===============
```

## Project Structure

```
bookbot/
├── main.py          # Entry point, CLI argument handling, output formatting
├── stats.py         # Text analysis functions (word count, character frequency, sorting)
└── books/           # Sample texts for analysis
    ├── frankenstein.txt
    ├── mobydick.txt
    └── prideandprejudice.txt
```

## What I Learned

- File I/O (`open()`, `.read()`)
- String manipulation and splitting
- Dictionary-based character counting
- Custom sort key functions
- CLI argument parsing with `sys.argv`
