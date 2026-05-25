# Spy-Themed Activity Books Generator

A Python program that generates spy-themed educational activity worksheets with built-in answer keys. Perfect for creating puzzle books and learning materials.

## Features

- 🕵️ Multiple activity types: Word searches, crosswords, cipher challenges, code-breaking puzzles
- 📄 Generate worksheets and answer keys automatically
- 📚 Bundle activities into complete workbooks
- 🎨 Clean, printable output formats
- 🔧 Easy-to-use command-line interface

## Project Structure

```
spy-themed-activity-books/
├── activities/              # Activity generators
│   ├── word_search.py      # Word search puzzle generator
│   ├── crossword.py        # Crossword puzzle generator
│   ├── cipher.py           # Cipher and code challenges
│   └── __init__.py
├── generators/              # Core generation logic
│   ├── worksheet.py        # Worksheet builder
│   ├── answer_key.py       # Answer key generator
│   └── __init__.py
├── utils/                   # Utilities
│   ├── pdf_export.py       # PDF generation
│   ├── word_bank.py        # Spy-themed word lists
│   └── __init__.py
├── main.py                 # CLI entry point
├── requirements.txt        # Python dependencies
└── examples/               # Example worksheets
```

## Installation

```bash
git clone https://github.com/leenasnyder/spy-themed-activity-books.git
cd spy-themed-activity-books
pip install -r requirements.txt
```

## Usage

```bash
# Generate a word search worksheet
python main.py --activity word-search --difficulty medium

# Generate a crossword puzzle
python main.py --activity crossword --theme spy

# Create a complete activity book
python main.py --book --output activity_book.pdf
```

## License

MIT License - feel free to use and modify for educational purposes.
