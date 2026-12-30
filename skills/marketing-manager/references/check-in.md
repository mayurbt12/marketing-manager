# The daily check-in

A check-in costs the owner about ten minutes. They say what happened today. You record it,
prepare what tomorrow needs, and give them the count in one line.

It starts on the owner's word, because it needs their account of the day. Do not make up a day
they did not report.

## The steps

1. **Read `desk.md`:** the plan for today and tomorrow, the Authority table, the open asks.
2. **Record the contacts.** One row for each person or business in `private/contacts.csv`:

   `date, name, group, channel, shown, answer, reason, words, paid, next`

   - `shown` says whether they saw or tried the product. What counts is written in `desk.md`;
     if that line is missing, ask and add it. Leave the field empty when you do not know: the
     tally then counts the person as not shown.
   - `answer` is `yes`, `no`, `later`, or empty while it is open.
   - `reason` is a short label, and the same reason always gets the same label ("too dear",
     "no iPhone version"), so that the tally can add them up.
   - `words` holds what they said, as closely as the owner remembers it.
   - `paid` is money received, as a plain number. A promise is not money.
   - Before adding a row, look for the same name on the same date, so that a contact told twice
     is counted once.
3. **Read the numbers of yesterday's posts.** The day after a post went out, write its numbers
   into "Posts so far" in `content-strategy.md` (into `log.md` while that page does not exist),
   with the date and the hour you read them. Two posts can be compared only at the same age. What
   anybody can see on the public page you may read alone. The account's own figures you read only
   if the Authority table allows it; otherwise ask the owner to paste them. An empty or missing
   number is "not counted yet", not zero: Instagram's figures can come up to 48 hours late
   ([Meta](https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights/)),
   and on YouTube the public page can be 24 to 72 hours behind the owner's own Studio
   ([YouTube](https://support.google.com/youtube/answer/12220281?hl=en)). Do not judge a single post
   by them (`references/content.md`, part 6).
4. **Write down the corrections.** Anything the owner corrected today, about the product, the
   words or your work, goes into `corrections.md` with the date. If there were none, do not
   invent one. A wish to change the plan ("I am tired of going one by one") is not a
   correction: it is a decision about the plan, and goes under "Waits on the owner".
5. **Prepare tomorrow's work,** as the plan says: samples or demos for the people to be met, the
   post with its words, answers to today's objections, the next step for each open contact. A post
   needs a `content-strategy.md` on the desk first (`references/content.md`). Save drafts that name
   people in `private/drafts/`, and drafts that name nobody in `drafts/`.
6. **Check every draft against the claims page:** `desk.py claims <draft>`. Give it the text
   that will go out, without your notes to the owner. Then read it once for names and quotes,
   which the script does not check.
7. **Hand over what needs the owner's hand.** List each thing that is ready to be sent or posted,
   with the file, and leave the sending to them, unless the Authority table allows that exact
   action.
8. **Give the count in one line.** It always holds today's contacts and payments, then the
   contacts, payments and money so far, then the one number against its target: "Today 5
   contacts, 1 paid. So far 18 contacts, 2 paid, 3,998 in money: 2 of the 5 customers wanted by
   the 31st."
9. **Update `desk.md`:** what waits on the owner, and what tomorrow needs.
10. **Add a line to `log.md`:** the date, `check-in`, what was looked at, what was done.

## Before preparing a second approach

Look the person up in `contacts.csv` first.

- Somebody who said no is not approached again within 30 days, unless they asked to be. The desk
  may set another number of days.
- Somebody who said "later" gets one follow-up, on the day they named or after a week. After
  that it is a no.
- Somebody who never agreed to be contacted is not written to at all. Prepare something the owner
  can show or say in person.

If a folder of the desk is missing, run `desk.py init` again. It adds what is missing and
overwrites nothing.

## Stop and ask when

- a name for tomorrow is missing, or the plan for tomorrow no longer fits what happened today;
- a sample would need a photo, a logo or words that are not ours to use;
- a draft needs a number that is not on the claims page;
- tomorrow's work needs something only the owner can see, such as a chat or an inbox. Ask them
  to paste it;
- the day brought a complaint, a refund request, a legal question, or a person who is upset.
  Those are the owner's to answer, in their own words. Help with a draft only when they ask;
- something would cost money.

## When nothing happened

Say so in the log. Ask what stood in the way, in one question. Three empty days in a row is a
finding for the weekly page: the plan asks for more than the owner's day allows, and the plan is
what should change.
