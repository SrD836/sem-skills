# Titles, covers and first lines
Packaging gets as much time as the piece, because the title, the cover and the first line are what a person sees before deciding. People form a first judgment of how a page looks in about 50 milliseconds (Lindgaard and others, 2006). A feed gives even less time than a page.

## Six title templates
Write at least one title per template, then keep the three a stranger scrolling past would most likely click.
1. **How to [big result] in [short time].** "How to double your newsletter replies in 4 weeks."
2. **If you're [this person], [warning].** "If you freelance in design, stop quoting by the hour."
3. **Full guide: how to [result] on command.** "Full guide: how to write a client brief in 20 minutes."
4. **The most important [thing] in the next [time].** "The most important skill to learn in the next 5 years."
5. **How to become so [good] it feels illegal.** "How to become so organized it feels illegal."
6. **The psychology behind [a thing people want].** "The psychology behind pages people finish."
The examples are mine, not anyone's real titles. The templates come from titles YouTube creators tested for years. To find more, search your topic on YouTube, sort by views, and write down the 10 most viewed titles from the last year.

Test for every candidate: if someone has to think about what the title means, drop it. Run `scripts/draft_check.py --kind title --text "..."` on the finalists.

## Cover
Three styles work. Pick one and stay with it across pieces.
- **A signature look.** The same style every time (for example black-and-white engravings with no words), so people know whose it is before they read the name.
- **The framework itself.** The diagram or the steps from inside the piece, under a shorter title.
- **One big picture and a few words.** A single image, three to six words.
Do not repeat the full title on the cover. A cover has one job, to get the click.

## First line
It must keep exactly the promise the title makes. Three shapes that work:
- **A "that's me" line.** "If you're anything like me, you check your analytics before breakfast."
- **A story with a twist coming.** "The first client I ever lost paid me on time."
- **A straight promise.** "How the feed picks posts, what it rewards and what that means for a small account."
Write 5 openers and keep the one you would keep reading. A common formula for the hook: a gap that makes you curious, a promise, a proof, one takeaway.

## The launch post
Do not post a piece as a bare card. Quote it with one idea from inside, and post a second quote a few hours later with a different angle. Each must stand alone for someone who never opens the piece.

## Quote posts that add something
| Instead of | Write |
|---|---|
| "True" | "True for me too: 3 of my last 10 posts got a reply, all 3 had a number in the first line." |
| "This" | "The part about the 48-hour window changed my schedule: I moved my best post from Friday night to Tuesday morning." |
| "So good" | "I disagree with step 3 for accounts under 500 followers, because [reason], but steps 1 and 2 hold." |
Check with `scripts/draft_check.py --kind quote --text "..."`. Quote while the original is still being shared, and keep what you add short enough to understand without clicking.

## Reruns and borrowed formats
Post your own best idea again after about 2 months with a new first line, keeping the idea and changing the title. Borrow a structure (a numbered teaching video, a thread that becomes an Article), not the text. Third-party sites report that X's creator payments in September 2026 only cover original posts, so copying has no upside even before ethics.
