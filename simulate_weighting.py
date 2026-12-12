"""Simulation: error-weighted card picking vs. uniform random picking.

Scenario (stated explicitly so the result can be checked):
  - A deck of 42 cards.
  - 10 "hard" cards: missed 3 times, never answered correctly  -> weight 5 + 2*3 - 0 = 11
  - 32 "familiar" cards: answered correctly 3 times, never missed -> weight 5 + 0 - 3 = 2
  - One round = 10 questions, picked without repeats (same rule as the study program).
We count how many of the 10 questions are hard cards, averaged over many rounds.

Weight rule used by the study program:
  weight = 5 + 2 * wrong - 1 * right, never below 1.
"""
import random

BASE_WEIGHT, WRONG_STEP, RIGHT_STEP, MIN_WEIGHT = 5, 2, 1, 1
QUESTIONS_PER_ROUND = 10
ROUNDS = 20000


def weight(wrong, right):
    return max(MIN_WEIGHT, BASE_WEIGHT + WRONG_STEP * wrong - RIGHT_STEP * right)


def draw_round(cards, weighted):
    """Pick one round of questions without repeats. cards = list of (is_hard, weight)."""
    remaining = list(range(len(cards)))
    hard_count = 0
    for _ in range(QUESTIONS_PER_ROUND):
        w = [cards[i][1] if weighted else 1 for i in remaining]
        chosen = random.choices(remaining, weights=w, k=1)[0]
        remaining.remove(chosen)
        hard_count += cards[chosen][0]
    return hard_count


def main():
    random.seed(1103)
    cards = [(1, weight(3, 0))] * 10 + [(0, weight(0, 3))] * 32
    weighted = sum(draw_round(cards, True) for _ in range(ROUNDS)) / ROUNDS
    uniform = sum(draw_round(cards, False) for _ in range(ROUNDS)) / ROUNDS
    print(f"Hard-card weight: {weight(3, 0)}, familiar-card weight: {weight(0, 3)}")
    print(f"Average hard cards per {QUESTIONS_PER_ROUND}-question round "
          f"({ROUNDS} simulated rounds):")
    print(f"  weighted picking: {weighted:.2f}")
    print(f"  uniform picking:  {uniform:.2f}")
    print(f"  ratio: {weighted / uniform:.2f}x")


if __name__ == "__main__":
    main()
