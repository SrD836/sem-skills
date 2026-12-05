**No, "30 points better" isn't right, and you shouldn't roll out on that number yet.**

## The number
- 14/20 to 18/20 is 70% to 90%. That's **+20 points**, or 4 more cases passing. It isn't 30. Check where the 30 came from before it reaches your team.
- Even +20 is optimistic, for these reasons:
  - **Same cases, many tries.** The loop kept whatever scored higher on the same 20 cases, up to 20 times. That selects for changes that fit those cases, and for lucky runs.
  - **One run per case.** Each case ran once, so a single flip could be noise. A 1-case gain is well within what an unchanged skill could show on a rerun.
  - **No holdout.** Nothing measures whether the gain carries over to new inputs.
  - **Self-grading.** Claude grades Claude's output. It tends to favor its own style, and the loop can drift toward text the grader likes rather than text your readers like.
  - **Unread verdicts.** You haven't checked whether the grader is judging correctly. A clean pass rate says nothing about that.

## What you can claim today
> "On my 20 development cases, graded by Claude, the tuned skill passed 18 versus 14 for the original. It hasn't been tested on unseen cases or checked by a human."

That's accurate. "It's 30 points better" or "it's better" isn't supported yet.

## Before rollout
1. **Read the diff.** Look at the 6 kept changes. Check for instructions or examples that copy your test cases, or that target the grader's wording.
2. **Read the grader's verdicts.** Start with the 4 cases that flipped, plus a sample of passes and fails. Confirm the grader is right.
3. **Measure the noise.** Run the old and new skill on the 20 cases 3 to 5 times each. If the old skill sometimes scores 16 or 17, the gain is smaller than it looks.
4. **Test on fresh cases.** Write 15 to 20 new cases the loop never saw. Run both versions on them and compare.
5. **Get a human read.** Have 2 or 3 of your writers pick the better intro, side by side, without knowing which skill wrote which. This is the check that matters most.
6. **Roll out gradually.** Give it to one or two writers first and keep the old skill file available.

## How to run the loop next time
- **Split your cases.**
  - Tuning set: the loop sees this.
  - Validation set: used to accept or reject changes.
  - Test set: touched once at the end, after the loop finishes.
  - Aim for 50 or more cases total.
- **Run each case 3 to 5 times.** Only keep a change if the gain is larger than the run-to-run noise you measured at the start. Don't keep changes that gain a single case.
- **Make the grader trustworthy.**
  - Use a different model or concrete rubric checks where you can, such as length, required elements and banned phrases.
  - Check the grader against your own labels on about 20 outputs, and only trust it if it agrees with you.
  - Don't let the agent edit the grader or the cases.
- **Log everything.** Save every attempt, diff, score and verdict, and read them in the morning. Keep the skill in version control so each change is reversible.
- **Report the right number.** Use the baseline and final scores on the untouched test set, with repeats, plus the human preference result. Say how many tries the loop used.

On a fair test the skill may well still be better. You just don't have evidence for the size of the gain yet.
