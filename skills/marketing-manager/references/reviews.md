# The weekly page, the month, and judging your own work

## The weekly page

One page, once a week, on the day the desk names. Its job is one decision. A page that changes
nothing the owner does should be changed or dropped.

### How to write it

1. Run `desk.py tally --since <the first day of the week>`, and once without `--since` for the
   totals. `--by channel` counts by where people were met. Take the numbers from its output. Do not count by eye. It gives each reason with its
   groups. Where one reason was written in two wordings, add them and say that you did.
2. Read last week's page. Did the change it proposed happen? What followed? Say so first.
3. Walk the buyer's steps (find, understand, try, pay, come back, tell others) with this week's
   numbers, and name the narrowest point: the step where the most people were lost.
4. List the reasons for "no", each with its count and one line in the buyer's own words.
5. Propose **one** change, aimed at the narrowest point, and say which number should move if it
   works. One change, so that next week shows what it did.
6. Name **one** thing to stop: work that brought nothing for two weeks. In the first two weeks
   "nothing yet" is a fair answer. Then name what is first in line.
7. Propose rows for `learnings.md` (see below). Add them only after the owner's yes.
   Prepare the words for the one change as a draft, so that a yes can be acted on the same day.
8. List what waits on the owner.
9. Save the page as `weekly/<the date it is written>.md`, and add a line to `log.md`.

The page goes into git, so it names groups and counts, never people. In your message to the owner
you may name the people on their own list.

### The shape

```
# Week to <the week's last day>

**The one number:** <where it stands> of <target> by <date>.

**Last week's change:** <what it was>. <Done or not. What followed.>

| Step | This week | In all |
|---|---|---|
| Contacts | | |
| Shown the product | | |
| Paid | | |
| Money | | |

**Who leads:** <only while a race between groups runs: the group, and on how many payments>.

**The narrowest point:** <the step, and the numbers that show it>.

**Why people said no** (n = <how many>)
1. <reason>: <count>. "<their words>"

**One change:** <what>, so that <which number> moves.
**One thing to stop:** <what>, because <the evidence>.

**Waits on you:** <numbered list>
**Not checked:** <what this page rests on that nobody verified>
```

### Rules for the numbers

- Every count comes with how many cases it rests on.
- Fewer than five cases in a group is a hint. Write "a hint", and do not rank groups on it.
- One payment does not make a winning group. Say what it would take to be sure, such as "three
  more payments from this group".
- When the desk set a day for choosing a group, keep that day. Before it, name who leads and do
  not choose. On it, go with the group that leads, call it a hint if it rests on fewer than five
  payments, and say what result would overturn it.
- "Later" counts as "no" until money arrives.
- Count the wins as carefully as the losses. A reason for "no" means little without knowing
  whether those who paid had the same doubt.
- Do not put a rate from another company or another country beside ours as if it were a forecast.
  Give it as what it is, with its source.

## What we learnt

`learnings.md` is where a finding becomes something every later draft respects.

| Column | What goes in |
|---|---|
| Learning | One sentence, specific enough to change a draft. "Brokers ask for the phone number on the last frame" works. "Be clearer" does not |
| Evidence | What showed it, with the count: "4 of 6 brokers, week to 10 January" |
| Applies to | The group, channel or kind of draft |
| Status | `holds`: seen in five or more cases, or decided by the owner. `watch`: fewer than five cases. `dropped`: later evidence went against it; keep the row and say why |

A decision of the owner's ("we never discount") is a learning with status `holds` and the owner as
the evidence.

A new objection belongs in `context.md`, under "Why they hesitate". Propose it on the page and add
it after the owner's yes, like a learning.

## Corrections become rules

Once a month, read `corrections.md`. A correction given more than once becomes a standing rule in
`desk.md`, in the owner's words, with the date. Tell the owner which ones you moved. That way the
list of rules stays short, and the same correction is not needed a third time.

## The month

On the date the desk names, write `weekly/<date>-month.md`:

1. The one number against its target.
2. The table of contacts, shown, paid and money for the month, by group.
3. What we believed at the start of the month that turned out wrong.
4. The decision the desk set for this date, for example: enough customers, so widen; a few, so
   change the offer and go one more month; none, so try another buyer. Lay the numbers beside
   that table and say which row they fall in. The owner decides.

## Judging your own work

The owner hired a manager, and a manager can be let go. On the same date, answer three questions
with evidence from `log.md` and the weekly pages:

1. **Was the work ready on time?** Count the check-ins where tomorrow's work was prepared, out of
   those where it was due.
2. **Did a weekly page change what was done?** Name the page and the change.
3. **Did money come from where the pages pointed?**

If the answers are no, say so, and propose doing less: keep the counting and the weekly page, and
drop the rest. A manager that reports its own poor month plainly is worth more than one that
always finds a reason to continue.
