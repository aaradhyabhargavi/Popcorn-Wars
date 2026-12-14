import random
import sys
import textwrap
import time

SPEED = 0.02   # seconds per character; set to 0 for instant text
WIDTH = 76     # wrap width for story text

# Popcorn eaten this round: (you, friend). Higher is better for you.
# E = eat evenly (a few kernels at a time), G = grab handfuls.
# Temptation 5 > Reward 3 > Punishment 2 > Sucker 0, which is what makes it a dilemma.
POINTS = {
    ("E", "E"): (3, 3),
    ("E", "G"): (0, 5),
    ("G", "E"): (5, 0),
    ("G", "G"): (2, 2),
}


def say(text="", pause=0.0):
    """Typewriter print. Every line starts with a two-space indent, which also
    acts as padding: if a terminal swallows the first character it prints, it
    swallows a space instead of a letter."""
    wrapped = textwrap.fill(text, width=WIDTH, initial_indent="  ", subsequent_indent="  ")
    sys.stdout.flush()
    time.sleep(0.05 if SPEED else 0)
    for ch in wrapped:
        sys.stdout.write(ch)
        sys.stdout.flush()
        if SPEED:
            time.sleep(SPEED)
    sys.stdout.write("\n")
    sys.stdout.flush()
    if pause and SPEED:
        time.sleep(pause)


def story(key, f):
    return {
        ("E", "E"): f"You and {f} take turns, a few kernels at a time, the bowl drifting "
                    f"between you. Nothing spills. The popcorn last exactly as long"
                    f"as you had planned it would.",
        ("E", "G"): f"You reach in politely. {f} reaches in like a raccoon. By the time "
                    f"your hand is back, half the bowl is in their lap and a good portion "
                    f"of it is on the blanket. You are left with crumbs and betrayal.",
        ("G", "E"): f"You go in with a full fist while {f} takes a few kernels. Apparently,"
                    f"betrayal tastes amazing, even if half of it is trickling down your sleeve. ",
        ("G", "G"): f"Two hands, two fists, one bowl. Popcorn everywhere! ",
    }[key]


def explain(key, f):
    return {
        ("G", "G"): (
            f"Economist Aaradhya here to explain what just happened: this is the Nash "
            f"equilibrium. Here, no player can improve their outcome by changing their strategy alone"
            f"Here, each player is playing based on the other ones best response. (If you had eaten evenly while {f} grabbed, you'd have "
            f"gotten even less.) However, this is also Pareto inefficient, which means there's "
            f"another outcome, eating evenly, that would leave both of you better off. "),
        ("E", "E"): (
            f"This is Pareto efficient: nobody can eat more without someone else "
            f"eating less, and not a kernel was wasted. It's the best result for the "
            f"two of you together. But it isn't an equilibrium. "),
        ("E", "G"): (
            f"{f} did better by undercutting you here , "
            f"and you'd have done better grabbing the popcorn too. "),
        ("G", "E"): (
            f"You did better by undercutting {f} this time but {f} would have "
            f"done better by grabbing too, and the next round they may well do exactly that."),
    }[key]


def ask(prompt):
    raw = input("  " + prompt).strip()
    if raw.lower() in ("q", "quit", "exit"):
        raise KeyboardInterrupt
    return raw


def intro():
    print()
    say("POPCORN WARS!!!!! >:)")
    say("-" * 40, 0.4)
    print()
    f = ask("Before we begin: who are you having a sleepover with tonight? ") or "Robert Pattinson"
    print()
    say("It's been raining since dinner, almost like the entire sky is ready to come down. "
        "Nobody is going anywhere tonight, which is fine because it's sleepover night anyway.", 0.6)
    say("The genuis amongst you both decided that the movie would be scarier with every light in the "
        "house switched off, which seemed like a brilliant idea right up until the "
        "first creepy noise. Now the TV is the only thing glowing, and it turns "
        "both your faces a slightly ghostly blue.", 0.6)
    say(f"You and {f} are buried to the chin in blankets on the living room couch, "
        f"neither of you willing to admit that everything is a little (quite) frightening. ", 0.6)
    say("Between you, balanced on the quilt, sits one bowl of popcorn. "
        "Warm. Salted. Gleaming with butter. Enough for two, if two behave.", 0.8)
    print()
    say("Here's the thing about popcorn in the dark: your hand finds the bowl before "
        "your mind has voted. Each round, right as the movie turns tense, you both "
        "reach in at the same moment, and neither of you can see what the other is "
        "about to do. You have two choices.", 0.4)
    print()
    say("E  =  Eat evenly. A few kernels at a time, passing the bowl back and forth.")
    say("G  =  Grab handfuls. Fast, greedy, and gloriously satisfying.", 0.4)
    print()
    say("But handfuls spill. In the dark, they slip down your front, bit by bit, and "
        "vanish into the blankets, and a bowl that's empty waaaaaay"
        "before the credits roll. Whoever eats more of what's left comes out ahead, and "
        "whoever eats less gets crumbs and regret. The best outcome for the two of "
        "you together is to eat evenly. The trouble is that grabbing is always "
        "tempting.", 0.4)
    say(f"{f} is half asleep and reaches at random every round. Type q whenever you "
        f"want the movie to end.", 0.3)
    return f


def payoff_matrix(f):
    a = f"{f} eats evenly"
    b = f"{f} grabs handfuls"
    w = max(len(a), len(b)) + 4
    print()
    print("  " + " " * 24 + a.ljust(w) + b)
    print("  " + "You eat evenly".ljust(24) + "3 , 3".ljust(w) + "0 , 5")
    print("  " + "You grab handfuls".ljust(24) + "5 , 0".ljust(w) + "2 , 2")
    print("  " + " " * 24 + f"(popcorn you ate, popcorn {f} ate)")
    print()


def main():
    try:
        f = intro()
    except (KeyboardInterrupt, EOFError):
        print()
        say("Leaving before the movie even starts? Fair enough.")
        return
    me = fr = rounds = grabs = 0

    try:
        while True:
            theirs = random.choice("EG")  # picked before you move, independent of you
            print()
            move = ask("Your move: (e)at evenly or (g)rab handfuls? ").upper()
            if move not in ("E", "G"):
                say("E or G, my friend. It's popcorn, not exam.")
                continue

            a, b = POINTS[(move, theirs)]
            me, fr, rounds, grabs = me + a, fr + b, rounds + 1, grabs + (move == "G")
            key = (move, theirs)

            print()
            say(f"You {'ate evenly' if move == 'E' else 'grabbed handfuls'}. "
                f"{f} {'ate evenly' if theirs == 'E' else 'grabbed handfuls'}.", 0.3)
            say(story(key, f), 0.3)
            say(f"Popcorn eaten this round: you {a}, {f} {b}. "
                f"Total so far: you {me}, {f} {fr}.", 0.3)
            print()
            say(explain(key, f))
    except (KeyboardInterrupt, EOFError):
        pass

    print()
    say("Leaving already? Fair enough. The credits have started to roll anyway. "
        "Somewhere in the dark, the last kernel rolls out of the bowl, and the "
        "television hums itself quietly to black.", 0.5)
    print()
    if not rounds:
        say("No rounds played. The popcorn lives to see another night.")
        print()
        return

    say(f"You played {rounds} round(s). Final tally: you {me}, {f} {fr}. "
        f"You grabbed handfuls {grabs} time(s).", 0.4)
    print()
    say("Here is the payoff matrix for the night you just had. Each cell shows "
        "how much popcorn each of you got:", 0.3)
    payoff_matrix(f)
    say("How to read it: grabbing is better for you whichever way your friend goes. "
        "If they eat evenly, grabbing gives you 5 instead of 3. If they grab, "
        "grabbing gives you 2 instead of 0. Economists call that a dominant "
        "strategy, and since it's true for both of you, you both grab and land on "
        "(2,\u00a02). That is the Nash equilibrium.", 0.3)
    say("But (3,\u00a03) is better for both of you. Eating evenly is Pareto efficient, "
        "while (2,\u00a02) is not. The equilibrium you reach is not the best outcome you "
        "could have had together, and that gap is the Prisoner's Dilemma.", 0.3)
    say(f"Since {f} picked at random, grabbing would have averaged about 3.5 per "
        f"round against 1.5 for eating evenly. That's why it's so tempting.", 0.8)
    print()

    if me > fr:
        say(f"As for tonight: you finished with more popcorn than {f}, and there's a "
            f"butter stain on your sleeve to prove it. Rational? Completely. Greedy? "
            f"A little. Just know that {f} spent the second half of the movie "
            f"watching the bowl instead of the screen.", 0.6)
    elif me < fr:
        say(f"As for tonight: {f} finished with more popcorn than you, and you're left "
            f"with a few crumbs and a bruised sense of fairness. Don't take it "
            f"personally. The bowl is a cruel teacher, and you now know exactly "
            f"what it's teaching.", 0.6)
    else:
        say(f"As for tonight: you and {f} finished perfectly level, which almost never "
            f"happens. Either you're both remarkably fair, or the bowl has a sense "
            f"of humour.", 0.6)
    print()
    say(f"Anyway. The rain is still going, the blankets are still warm, and the "
        f"movie is long over. Good night, and tell {f} to stop stealing the quilt.")
    print()


if __name__ == "__main__":
    main()
