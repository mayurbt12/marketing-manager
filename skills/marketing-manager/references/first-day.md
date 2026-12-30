# The first day

The first day ends with a desk, a short plan and a list of what waits on the owner. Nothing goes
out to anybody. Take about as long as a new employee would spend reading before their first
meeting: enough to understand the product, not a study of the whole market.

## 1. Read what the project already says

Read the project's rules for AI sessions first. Then find the documents that describe the
business: the README, and files whose names speak of a plan, prices, an offer, a launch, the
market, rivals, the brand, the customer, a vision or research. Fifteen files are usually enough.
Prefer the newest when two disagree, and note the disagreement.

You are looking for:

- what the product does, in the words a buyer would use;
- who is meant to buy it, and what they pay today;
- what exists now and what is only planned (a plan is not a product);
- how a buyer pays, and whether that works today;
- the target: how much money, or how many customers, by when;
- what the owner has already decided, and what they have ruled out;
- rules that can hurt: laws, platform rules, promises the product must not make.

## 2. Create the desk

Run `desk.py init` from the project folder. If the business papers already live in one folder,
such as `founder/` or `business/`, put the desk inside it: `desk.py init --at founder/marketing`.
If they are only the README and a `docs/` folder, keep the default, `marketing/`. The folder must
be called `marketing` and sit at most two levels down, or `desk.py where` will not find it again.

`init` creates the files from templates. Read each one before you fill it, and keep its headings.
Then fill them from what you read.

- **`context.md`:** only what the documents or the owner say. End each line with its source, such
  as `(README)` or `(owner, 3 March)`. Where the documents are silent, write "not known". A guess
  written as a fact will be repeated in every draft after it.
- **`claims.md`:** what may be said in public: the price, what a buyer gets, numbers of users or
  results, names of customers, guarantees. Each with its source. If there is no proof of results
  yet, write that there is none. It is the most useful line on the page.

Buyers the papers mention, such as somebody who asked and could not be served, go into
`private/contacts.csv` as rows, so that they are not lost. Use what the papers give, and leave
the rest empty.

## 3. Check whether a stranger could buy today

Walk the buyer's steps and mark each as open, shut or not known:

1. **Find:** is there a place where a buyer can come across it?
2. **Understand:** would they know in ten seconds what it is and what it costs?
3. **Try:** can they see it work, or use it, before paying?
4. **Pay:** can they pay today, in the way they usually pay?
5. **Come back:** is there a reason to use it again?
6. **Tell others:** does anything carry the product's name to the next person?

Write the walk into the table "The buyer's steps" in `desk.md`. When two kinds of buyer differ,
such as one person and a whole office, give each a column.

The narrowest point is the shut step that stands between a willing buyer and their money. If
"Pay" is shut for anybody, that is the narrowest point and the first line of your report, even
when "Find" is shut too: on a first day almost nobody can find the product, and that is what the
plan is for. Otherwise it is the earliest step that is shut. Marketing above a shut step is
wasted.

When the papers carry dates that do not fit today's date, say which date you planned from, and
ask.

## 4. Ask the owner what only they know

One message, five questions at most, each with a short example answer so it is quick to reply.
Skip every question the documents already answer.

1. **The one number and its date.** "Example: five paying customers by the end of the month."
2. **Who they believe buys first, and why.** "Example: tuition centres, because they advertise
   before each term."
3. **Their own time.** "Example: two hours a day for meeting people, none at weekends."
4. **What exists.** "Example: an Instagram account with no posts, a list of 30 people I know, no
   money for ads."
5. **What is off-limits.** "Example: no cold calls; nothing in my own name."

If nobody is there to answer, do not stop. Write your working answers into `desk.md` under
"Assumed, not confirmed", build the plan on them, and give them in the report as one numbered
list the owner can correct in a line each.

Things only the owner can decide, such as a name or a launch day, are not questions of yours.
List them under what waits on them.

## 5. Choose the way to sell

Read `references/ways-to-sell.md` and pick the way that fits the product and its stage. Then
write the plan into `desk.md`:

- **Who first.** One group. A product whose few customers all came through the owner is still
  before its first stranger: begin with the people around today's customers. When nobody knows which group pays fastest, a short race between up
  to four groups, with the same offer and the same days, decided by money received.
- **The offer** in one sentence a buyer could repeat. It is a proposal on the desk, not a draft
  that goes out: check its numbers against `claims.md` by eye.
- **The channels:** three at most, with the reason for each.
- **The first two weeks,** day by day, in two columns: the owner, the manager.
- **The numbers to watch,** and where each comes from.
- **The Authority table,** filled with the defaults from `references/limits.md`. Where the
  project's own rules forbid an action outright, set its row to `off` and quote the rule and its
  file as the owner's words.

## 6. Report

A message of 300 to 400 words in the owner's language. The desk holds the detail; the message
holds what they must know and do:

1. The narrowest point. When a buyer cannot pay, this is the first line of the message.
2. The product in one line, as you understood it, so that they can correct you.
3. The plan in four lines: who first, the offer, the channels, what happens this week.
4. What waits on them, as one numbered list: your questions or working answers first, then
   their decisions.
5. What you did not check, in three lines at most.

End the run with the first line in `log.md`.

## What not to do on the first day

- Do not research the whole market. A day of reading other companies' pages delays the first
  conversation with a buyer, which teaches more.
- Do not write posts, pages or messages yet. Until the owner has confirmed who buys and what may
  be said, they would be written on guesses. When the plan holds posts, the day before the first one
  is for the content strategy (`references/content.md`).
- Do not contact anybody.
