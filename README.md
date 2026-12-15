# Demo Video : https://queensuca-my.sharepoint.com/:v:/g/personal/25xw36_queensu_ca/IQACdzVq6TB8QpbeCvAxwB5pASLmVk9aLC6oT1TsdwE4j64?e=Ntm4uh



# PassLab — Interactive Password Security Simulator

CISC 121 Individual Project

## Project Description

PassLab is a local Python desktop application that helps users explore password security through interactive feedback. It demonstrates how password length, character variety and predictable patterns affect a simplified strength rating. It also lets users generate random passwords with customizable settings.

## Features

- Real-time password analysis with a color-coded strength meter and improvement suggestions.
- Detection of common password words, consecutive repeated characters, ascending and descending number and letter sequences, QWERTY keyboard-row patterns, and adjacent repeated substrings of two to four characters.
- Password generation using Python's `secrets` module, with an adjustable length of 8–64 characters.
- Four selectable character categories: uppercase letters, lowercase letters, numbers and symbols. Every selected category appears at least once.
- Show/hide password control and direct transfer of generated passwords to the analyzer.
- Dark-themed graphical interface built with Tkinter and ttk.

## Installation

Install Python 3 with Tkinter support from [python.org](https://www.python.org/downloads/). No third-party Python packages are required. Tkinter is normally included with the standard Windows installer; some Linux distributions require a separate Tkinter system package.

Download or clone the repository, then open a terminal in the project folder. To check Tkinter, run `python -m tkinter` and close the test window.

## How to Run

```bash
python project.py
```

On Windows, `py project.py` is another option. On some macOS or Linux systems, use `python3 project.py`.

In the **Strength Analyzer** tab, type a fictional password and observe the rating and suggestions. Try `password123`, `987654321`, and `abcabcabc` to explore different patterns.

In the **Password Generator** tab, select a length and character categories, then click **Generate Password**. Click **Analyze Generated Password** to transfer the result to the analyzer. If no category is selected, the program displays an error message instead of generating a password.

## Technical Implementation

The program uses functions, lists, conditions, nested loops, string slicing, and Boolean expressions to detect password patterns. Tkinter event callbacks and `StringVar.trace_add()` update the analysis as the user types. The generator uses `secrets.choice()` and checks that every enabled character category is represented in the result.

The rating is a simplified educational heuristic, not a guarantee of real password security. The pattern detector is limited and does not check breached passwords. Use fictional passwords only; do not enter real account credentials. The application runs locally without an internet connection.

