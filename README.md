# Spell Checker App

## Project Overview

A Python-based Spell Checker application developed as part of the **Pynexia Python Programming Internship – Week 2**.

The application detects spelling mistakes in user-provided text, highlights incorrect words in real time, and provides ranked correction suggestions using Levenshtein distance and word frequency.

## Features

- Real-time spelling mistake detection.
- Highlighting misspelled words in red.
- Levenshtein distance calculation.
- Frequency-based spelling suggestions.
- Automatic spelling correction.
- Total word and spelling mistake counter.
- Clear text functionality.
- User-friendly graphical interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Graphical user interface |
| PySpellChecker | Spelling detection and suggestions |
| Regex | Text processing and word extraction |
| Levenshtein Distance | Word similarity calculation |

## Installation

Make sure Python is installed on your computer.

Install the required dependency:

```bash
pip install pyspellchecker
```

## How to Run

Run the following command:

```bash
python spell_checker.py
```

## How to Use

1. Launch the application.
2. Enter or paste text into the input area.
3. Misspelled words will automatically be highlighted in red.
4. Click **Check Spelling** to display correction suggestions.
5. Click **Auto Correct** to replace misspelled words with the highest-ranked suggestions.
6. Click **Clear** to reset the application.

## Example

**Input:**

```text
I am lerning Python. It is a beautifull langauge.
```

**Expected correction:**

```text
I am learning Python. It is a beautiful language.
```

## Project Structure

```text
Spell-Checker-App/
├── spell_checker.py
├── requirements.txt
└── README.md
```

## Learning Outcomes

- Python GUI development using Tkinter.
- Natural Language Processing fundamentals.
- String manipulation and regular expressions.
- Implementation of the Levenshtein distance algorithm.
- Frequency-based candidate ranking.
- Event-driven programming.

## Limitations

The application supports English spelling correction. It does not perform grammatical or contextual correction.

## Author

**Shimaa Mostafa**

Python Programming Intern at Pynexia.

## Acknowledgments

Special thanks to Pynexia for providing this internship opportunity and practical Python programming tasks.