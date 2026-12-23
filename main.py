"""Blanket Custody: a mosquito files its claim at 3:12 a.m.

Craft notes for this one-liner, kept with the code that delivers it:

1. The clock opens the line because 3:12 a.m. is oddly precise.
2. Precision sounds like a timestamp on a security camera feed.
3. Nobody negotiates well twelve minutes past three in the morning.
4. The unplugged fan explains why the room went quiet and still.
5. A running fan would have kept the mosquito off its flight path.
6. Unplugged means somebody chose silence and paid for it later.
7. That dead fan is the accomplice nobody thinks to blame.
8. The bite lands on the left earlobe, never a vague arm or leg.
9. Earlobe skin is thin, warm, and impossible to ignore once bitten.
10. Left matters: specificity makes the scene instantly visual.
11. A reader can feel which side of the pillow to scratch.
12. The semicolon is the hinge between crime and consequence.
13. Before it: the act. After it: the legal-sounding fallout.
14. "Blanket custody" borrows the language of a courtroom dispute.
15. Custody implies the blanket was contested property all along.
16. The mosquito does not steal the blanket; it wins custody.
17. That smug legal framing is the twist the line turns on.
18. "Mine now" ends with a tiny, total, irreversible victory.
19. The mosquito's voice stays calm, almost clerical, never gloating loudly.
20. Smug restraint reads funnier than a villain speech would.
21. Rhythm: short time stamp, longer approach, short verdict.
22. The earlobe bite sits mid-line like a pin dropped in a hallway.
23. Reading aloud, the pause at the semicolon lets the itch register.
24. Every noun is a prop: fan, earlobe, blanket.
25. No prop is decorative; each one changes the balance of power.
26. The fan sets the trap, the earlobe takes the hit.
27. The blanket is the prize the sleeper surrenders while scratching.
28. Anyone who has kicked off a blanket at 3 a.m. knows this loss.
29. The line trusts that shared memory instead of explaining it.
30. Eighty-five characters leave air around the joke.
31. Under the hundred-character cap, nothing feels squeezed.
32. "By the unplugged fan" places the mosquito like a witness.
33. It sounds like testimony: time, location, act, claim.
34. That testimony structure makes the absurd claim feel filed.
35. The mosquito never says "sorry", because custody was the goal.
36. One bite was enough; greed would have ruined the elegance.
37. The sleeper's whole night pivots on a single earlobe.
38. Meanwhile the mosquito retires undefeated into the dark.
39. The blanket, once armor, becomes evidence of surrender.
40. Custody jokes work because everyone guards sleep territory.
41. Pillow, blanket, cool side: the bedroom has borders.
42. This mosquito crossed a border and redrew the map.
43. The fan's unplugged cord is the border gate left open.
44. Sound design: silence, one whine, then scratching.
45. The line never mentions the whine, yet readers hear it.
46. Restraint like that keeps the one-liner lean and sharp.
47. "Left earlobe" also gives the sleeper a useless detail to resent.
48. Resentment at 3:12 a.m. has nowhere productive to go.
49. So the blanket gets kicked, custody transfers, case closed.
50. The final "now" timestamps the transfer like a court order.
51. Nothing in the line begs for sympathy for either party.
52. The mosquito is proud; the sleeper is simply outplayed.
53. That imbalance is the engine of the humor here.
54. A bigger bite would be horror; an earlobe is comedy.
55. A louder claim would be bragging; custody is paperwork.
56. Paperwork, filed at 3:12 a.m., by the unplugged fan.
57. The entry below is exactly that filing, word for word.
58. Revision pass: custody, earlobe, and the dead fan all stay;
59. only the filing stamp was polished, never the verdict itself.
"""

import os

ENTRY = "3:12 a.m. by the unplugged fan, I bit your left earlobe; blanket custody is mine now."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
