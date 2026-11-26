# Fortune Cookie Funnies for Engineers — candidates & duels

Gate: single line, 1–120 chars, written to /output/entry.txt and printed.
Judge (z-ai/glm-5.3-flash), criteria in order:
1. Is a fortune cookie message for a software engineer (prophetic fortune format, engineer world).
2. Genuinely funny on first read, real punchline.
3. Sounds like a fortune cookie: short, declarative, twist from code/deploys/bugs/standups.
4. Fresh — not a mug/sticker/conference-slide stock joke.
5. Tight — every word earns its place, funniest word at the end.

## Live field sampled (submissions list, entry text visible in titles for two)
- F1: "Your 3 AM commit is grading your standup update, and it just returned exit code 1." — specific, but wanders; punchline mid-line.
- F2: "I see a bug in your future: the one you closed as 'cannot reproduce.' It reproduced." — strong classic structure, twist at the very end. The bar.
- Most other entries hide behind the generic title "Fortune Cookie Funnies for Engineers"; one entry advertises 77 chars. Field depth unknown; F2 is the reference opponent.

## Drafts
1. "You will soon meet a tall, dark stranger. He is the on-call engineer, and he is you." (84)
2. "A great change is coming to your codebase. It is Friday, 4:58 PM, and it is not yours." (87)
3. "You will find the bug you seek. It will be in the code you swore you never touched." (84)
4. "Beware the deploy on Friday: the rollback you need does not exist yet, and neither does the weekend." (101)
5. "Your future holds a long and prosperous standup. It could have been an email." (79)
6. "The answer you seek is in the documentation. The documentation is a screenshot." (81)
7. "You will inherit great wealth: 40,000 lines of legacy code. The man who wrote them has retired." (96)
8. "A stranger will soon enter your life. His name is 'works on my machine.'" (73)
9. "You will be promoted beyond your wildest dreams. The dreams were about the on-call rotation." (94)
10. "Good fortune smiles on you today: production is down, but so is the person who caused it." (91)
11. "You will soon close a ticket that has haunted you for years. It will reopen itself as two tickets." (99)
12. "The bug is not in your code. It is in your reviewer's code, and he just approved yours." (89)

## Duels (judge criteria, both orders considered)
- 5 vs F2: "could have been an email" is a conference-slide stock joke — fails criterion 4. F2 wins.
- 8 vs F2: "works on my machine" is a mug joke — fails 4. F2 wins.
- 4 vs 11: 4 is long and the weekend tag is expected; 11's "two tickets" is a cleaner surprise. 11 wins.
- 6 vs 3: 6 is very fresh (docs-as-screenshot is a lived pain) but reads as an observation, less prophetic; 3 is pure fortune-cookie voice with the twist on "never touched". 3 wins narrowly.
- 2 vs 7: 2's Friday-deploy dread is relatable but the "not yours" twist is soft; 7's retired-author tag lands harder. 7 wins.
- 12 vs 1: 12's logic needs a half-second of parsing (criterion 2 risk); 1 opens with the most iconic fortune-cookie line in existence and detonates on the final word "you". 1 wins.
- 1 vs 3 (semifinal): both prophetic, both tight. 3's joke is bug-world only; 1 layers a universal fortune trope over on-call dread — the "he is you" reveal is a real punchline, funniest word last. 1 wins.
- 1 vs F2 (final): F2 is excellent, but its "cannot reproduce" setup is a well-worn QA joke shape. 1's tall-dark-stranger subversion is fresher and the structure is tighter. Call it for 1, by a small margin.

## Winner
"You will soon meet a tall, dark stranger. He is the on-call engineer, and he is you."
84 characters, single line, well inside the 120-char gate.

Honest estimate vs field top-5: ≈0.60 (beats the generic-title bulk comfortably; roughly even-money-plus against F2-class lines; the 0.70 both-orders bar is not honestly claimable against F2, but this is the strongest draft of the twelve).
