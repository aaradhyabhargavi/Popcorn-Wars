# The-Popcorn-Wars: *A story-driven Prisoner's Dilemma game in Python.*
Sleepover at your place? Bring a friend (or Robert Pattinson). Just remember: trust is a scarce resource.

It's raining, the lights are off, the movie is terrifying, and there is exactly one bowl of popcorn between you and your friend. Eat evenly and you both eat well. Grab handfuls and you eat more, as long as they don't grab too. Get it wrong and you're left with crumbs and a bruised sense of fairness.

Popcorn Wars is a terminal game that teaches one of the most famous ideas in game theory by making you feel it. You play as many rounds as you like, and after every round a narrator tells you what just happened and why economists care.

```
you pick: eat evenly (E) or grab handfuls (G)
  → your friend, half asleep, picks at random
  → you see how much each of you actually ate
  → a short scene plays out, then the narrator explains the economics
  → repeat until you type q
  → final tally, full payoff matrix, and the verdict on your night
```

Python standard library only. No installs, no setup.

## Run it

```
python popcorn_wars.py        # then follow the prompts; press q at any time to end the movie
```

If the text feels slow, set `SPEED = 0` at the top of the file to print instantly.

## How the code works

The whole game is one file, built from a handful of small blocks.

**The payoff table (`POINTS`).** This is a dictionary that maps each pair of choices to the popcorn each person eats. The numbers are what make this a dilemma because grabbing while your friend eats evenly pays 5 (the temptation), both eating evenly pays 3 each (the reward), both grabbing pays 2 each (the punishment), and eating evenly while your friend grabs pays 0 (utter betrayal). And, because 5 > 3 > 2 > 0, grabbing always looks better for you, even though mutual grabbing leaves both of you worse off than mutual sharing.

**The typewriter (`say`).** Prints text one character at a time so the story feels told rather than dumped. It wraps lines to 76 characters, indents every line by two spaces, and does nothing fancy when `SPEED = 0`.

**The story (`story`) and the economics (`explain`).** Both are lookups keyed on what happened that round, one entry for each of the four outcomes. `story` gives the funny narration, and `explain` names the concept at work: Nash equilibrium, Pareto efficiency, or the temptation to undercut.

**The questions (`ask`).** A wrapper around `input()` that treats `q`, `quit` or `exit` as a signal to end the movie. It works by raising `KeyboardInterrupt`, which the main loop catches, so quitting always leads to the final summary instead of a crash.

**The setup (`intro`).** Sets the scene, asks who you're having the sleepover with, and explains the two choices. Your friend's name is used throughout the rest of the game. If the name is left blank then Robert Pattinson is your guest. He seems to turn up everywhere these days, a sleepover on your couch is hardly a stretch.

**The game loop (`main`).** Each round your friend's move is drawn with `random.choice`, you enter yours, the payoffs are looked up in `POINTS`, and the totals update. When you quit, it prints the final tally, the payoff matrix (`payoff_matrix`), a plain-English walk through why grabbing is tempting, and a verdict depending on whether you finished ahead, behind or level.

## The Economics

**Prisoner's Dilemma** is a game where two people each choose between cooperating and betraying, and the choice that looks best individually leads to a worse result for both. Here, cooperating is eating evenly and betraying is grabbing handfuls.

- **Dominant strategy.** A choice that is best for you no matter what the other person does. Grabbing is dominant here: if your friend eats evenly, grabbing gets you 5 instead of 3, and if they grab, grabbing gets you 2 instead of 0.
- **Nash equilibrium.** An outcome where nobody can do better by changing only their own choice. When both players have a dominant strategy, they land on it. Here that is (grab, grab), worth 2 each.
- **Pareto efficiency.** An outcome is Pareto efficient if nobody can be made better off without making someone else worse off. (3, 3) is Pareto efficient, while (2, 2) is not, since both players could be better off.

That gap between the outcome rational players reach and the outcome they could have reached together is the dilemma. It is behind price wars, arms races, overfishing and climate negotiations.

In this version your friend picks at random, so grabbing averages 3.5 popcorn a round against 1.5 for eating evenly, which is why it's so tempting. In the real world the game is usually repeated against a player who remembers what you did, and that changes everything.

## Mod Ideas
- Replace the random friend with a **tit-for-tat** player, who copies whatever you did last round, and see whether cooperation survives.
- Add a **grudge** friend who never forgives a single grab.
- Track your **cooperation rate** across rounds and show it in the final summary.
