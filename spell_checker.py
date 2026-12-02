
import tkinter as tk
from tkinter import scrolledtext
from spellchecker import SpellChecker
import re

# Initialize the spell checker
spell = SpellChecker(distance=2)

# Create the main window
root = tk.Tk()
root.title("Spell Checker App")
root.geometry("850x650")
root.configure(bg="#f0f4f8")

# Store the scheduled checking task
check_job = None


# Calculate Levenshtein distance
def levenshtein_distance(a, b):
    previous = list(range(len(b) + 1))

    for i, char_a in enumerate(a, 1):
        current = [i]

        for j, char_b in enumerate(b, 1):
            insertion = current[j - 1] + 1
            deletion = previous[j] + 1
            substitution = previous[j - 1] + (char_a != char_b)

            current.append(
                min(insertion, deletion, substitution)
            )

        previous = current

    return previous[-1]


# Generate ranked spelling suggestions
def get_suggestions(word):
    candidates = spell.candidates(word.lower()) or set()

    ranked = sorted(
        candidates,
        key=lambda candidate: (
            levenshtein_distance(word.lower(), candidate),
            -spell.word_frequency[candidate],
            candidate
        )
    )

    return ranked[:5]


# Check spelling and highlight incorrect words
def check_spelling():
    global check_job
    check_job = None

    text = text_area.get("1.0", "end-1c")

    # Remove previous highlights
    text_area.tag_remove("misspelled", "1.0", tk.END)

    # Enable the results area
    result_area.config(state=tk.NORMAL)
    result_area.delete("1.0", tk.END)

    # Extract words from the text
    matches = list(re.finditer(r"[A-Za-z]+(?:'[A-Za-z]+)?", text))

    words = [match.group().lower() for match in matches]

    # Find incorrect words
    incorrect_words = spell.unknown(words)

    error_count = 0

    for match in matches:
        word = match.group()

        if word.lower() in incorrect_words:

            # Get the word position
            start = f"1.0+{match.start()}c"
            end = f"1.0+{match.end()}c"

            # Highlight the incorrect word
            text_area.tag_add("misspelled", start, end)

            error_count += 1

    # Display suggestions
    for word in sorted(incorrect_words):
        suggestions = get_suggestions(word)

        result_area.insert(tk.END, f"Incorrect word: {word}\n")

        if suggestions:
            result_area.insert(
                tk.END,
                f"Suggestions: {', '.join(suggestions)}\n\n"
            )
        else:
            result_area.insert(
                tk.END,
                "No suggestions available.\n\n"
            )

    if not incorrect_words:
        result_area.insert(tk.END, "No spelling mistakes found!")

    result_area.config(state=tk.DISABLED)

    # Update statistics
    status_label.config(
        text=f"Total words: {len(words)} | "
             f"Spelling mistakes: {error_count}"
    )


# Real-time spell checking
def real_time_check(event=None):
    global check_job

    if text_area.edit_modified():
        text_area.edit_modified(False)

        if check_job is not None:
            root.after_cancel(check_job)

        check_job = root.after(400, check_spelling)


# Manual spell checking
def manual_check():
    global check_job

    if check_job is not None:
        root.after_cancel(check_job)
        check_job = None

    check_spelling()


# Automatically correct misspelled words
def correct_text():
    text = text_area.get("1.0", "end-1c")

    def replace_word(match):
        word = match.group()

        if word.lower() not in spell:
            suggestions = get_suggestions(word)

            if suggestions:
                corrected = suggestions[0]

                # Preserve capitalization
                if word.isupper():
                    return corrected.upper()

                if word.istitle():
                    return corrected.capitalize()

                return corrected

        return word

    corrected_text = re.sub(
        r"[A-Za-z]+(?:'[A-Za-z]+)?",
        replace_word,
        text
    )

    text_area.delete("1.0", tk.END)
    text_area.insert("1.0", corrected_text)

    manual_check()


# Clear all text
def clear_text():
    text_area.delete("1.0", tk.END)
    manual_check()


# Application title
title_label = tk.Label(
    root,
    text="Spell Checker App",
    font=("Arial", 24, "bold"),
    bg="#f0f4f8",
    fg="#183153"
)
title_label.pack(pady=15)

# Input label
input_label = tk.Label(
    root,
    text="Enter your text:",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
)
input_label.pack(anchor="w", padx=25)

# Text input area
text_area = scrolledtext.ScrolledText(
    root,
    height=9,
    font=("Arial", 14),
    wrap=tk.WORD
)
text_area.pack(fill="both", expand=True, padx=25, pady=8)

# Configure spelling mistake highlight
text_area.tag_config(
    "misspelled",
    foreground="red",
    background="#ffe4e4",
    underline=True
)

# Enable real-time checking
text_area.bind("<<Modified>>", real_time_check)

# Buttons container
button_frame = tk.Frame(root, bg="#f0f4f8")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Check Spelling",
    command=manual_check,
    bg="#2563eb",
    fg="white",
    font=("Arial", 11),
    width=15
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="Auto Correct",
    command=correct_text,
    bg="#16a34a",
    fg="white",
    font=("Arial", 11),
    width=15
).pack(side=tk.LEFT, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    command=clear_text,
    bg="#dc2626",
    fg="white",
    font=("Arial", 11),
    width=12
).pack(side=tk.LEFT, padx=5)

# Suggestions label
tk.Label(
    root,
    text="Spelling Suggestions:",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
).pack(anchor="w", padx=25)

# Suggestions area
result_area = scrolledtext.ScrolledText(
    root,
    height=10,
    font=("Arial", 11),
    wrap=tk.WORD,
    state=tk.DISABLED
)
result_area.pack(fill="both", expand=True, padx=25, pady=8)

# Statistics
status_label = tk.Label(
    root,
    text="Total words: 0 | Spelling mistakes: 0",
    font=("Arial", 11),
    bg="#f0f4f8",
    fg="#183153"
)
status_label.pack(pady=10)

# Run the application
root.mainloop()
