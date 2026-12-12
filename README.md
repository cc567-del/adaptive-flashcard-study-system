# Adaptive Flash Card Study System

A text-based flash card program in Python that shows the questions I miss more often than the ones I already know. I built it for my own exam preparation in Intermediate Macroeconomics (ECON 3123) as the final project of CS 1103 (Python), Oklahoma State University, Fall 2026.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cc567-del/adaptive-flashcard-study-system/blob/main/flashcards.ipynb)


## The problem

Normal review treats every question the same, so I kept spending time on things I already knew. I wanted to practice my own mistakes with the answer hidden, and see the weak ones more often.

## What it does

- Loads a question bank from a JSON file and asks questions one at a time.
- Checks each answer (ignores extra spaces and capital letters) and keeps a record of right and wrong answers for every card.
- **Picks harder cards more often.** Each card has a weight: `weight = 5 + 2 × wrong − 1 × right`, never below 1. A card is drawn with probability proportional to its weight, and no card repeats within a round.
- **Re-asks missed cards with recursion.** After each round, the review function calls itself with only the cards still missed. It stops when none are left, or after 5 review rounds.
- Saves progress to the JSON file when you quit, so the history is still there next time.
- Does not crash on bad input or bad data: missing or corrupted file (falls back to 4 built-in cards), malformed records (skipped), blank answers (asked again), invalid menu input, and save errors are all handled with specific exceptions.

## Design

| Class | Responsibility |
| --- | --- |
| `Card` | One question, its answer, topic, and right/wrong counts; checks answers and computes its weight |
| `Deck` | Loads and saves the JSON file; draws cards by weight |
| `StudySession` | Runs a round, scores it, and does the recursive review of missed cards |

All classes have a constructor, getters and setters (with validation, for example counts cannot be negative), and two string representations (`__str__`, `__repr__`). `main()` runs the menu loop.

The design went through six graded drafts over the semester. The most useful trade-off: one draft asked every card once per round (so weights only changed the order), another drew 10 times with replacement (so a hard card could repeat). The final version draws 10 cards by weight **without repeats**, which fixes both problems.

## Does the weighting work?

`simulate_weighting.py` compares weighted picking with uniform random picking.

Scenario: a 42-card deck, 10 hard cards (missed 3 times, weight 11) and 32 familiar cards (answered correctly 3 times, weight 2), 10 questions per round, 20,000 simulated rounds.

| Method | Hard cards per 10-question round |
| --- | --- |
| Weighted picking | 5.62 |
| Uniform picking | 2.39 |

Weak cards show up about 2.3 times as often. This is a simulation of the picking rule under the stated scenario; the size of the effect depends on how far apart the weights are.

Run it with: `python simulate_weighting.py`

## How to run

1. Open the notebook in Google Colab (badge above), or open it in Jupyter.
2. Upload the question bank JSON file to the same folder.
3. Run all cells and follow the menu.

## Question bank

The deck I used to study is based on my course material, so it is not included here. `sample_cards.json` contains a small set of general textbook questions in the same format.

## Testing

I tested these cases before submitting: all correct on the first round; a miss answered correctly in review; always wrong (review stops at round 5); blank answer; typing `quit`; letters or an out-of-range number at the menu; missing file; corrupted file; some malformed cards; wrong file extension; negative counts; and progress still there after saving and reopening.

## Notes

Python syntax was written with help from an AI assistant, as the course allowed. I designed the logic, class structure, weighting rule and error handling, and tested the program myself.

Result: the project scored 50/50 and I finished the course with an A.
