# marketing-manager

A standing AI marketing manager for [Claude Code](https://claude.com/claude-code). You give it a
product, whatever the product is, and it holds the marketing job: it learns the product from your
own files, keeps a desk in your project, prepares tomorrow's work every day, and tells you each
week whether money came and what to change.

It prepares. You send, post, pay and decide.

> **Version 0.2.0 is an early release.** Version 0.1.0 was tried in eight test runs on five
> products, not yet through a real month of selling. The content rules, new in 0.2.0, have not been
> through a test run. Read [How it was tested](#how-it-was-tested) and
> [Known limits](#known-limits).

## What it is, and what it is not

It is a manager for an owner who builds a product and has little time left for marketing. It
answers for the work and for the numbers.

It is not marketing that runs by itself. Agents left alone with a product's marketing have
produced posts and messages, not customers: one ran 50 times, sent 76 cold emails and wrote 13
posts for [no sign-up and no revenue](https://dev.to/admin_chainmail_6cfeeb3e6/50-sessions-in-my-ai-ceo-has-made-0-heres-every-strategy-it-tried-2p3i);
another posted 235 replies, won [no customer, and had its account held back](https://dev.to/jay_guthrie_8acc3733d3f33/i-built-a-7-agent-ai-marketing-crew-235-replies-binzsh-revenue-4928).
Early products are bought from a person the buyer trusts. So this manager is built to make that
person's hours count, and to leave every button that reaches other people in their hand.

## What you get

**A first day.** Say `marketing manager, start` in your project. It reads your README, your plans
and your prices, and writes the product down in brief, with the source of every line. It checks
whether a stranger could buy today: find the product, understand it, try it, pay. It asks you at
most five questions. Then it proposes who to sell to first, one offer, three channels at most,
and the first two weeks day by day.

**A daily check-in.** Tell it what happened today. It records every contact, prepares what
tomorrow needs, checks each draft against what you may say in public, and gives you one line:

```
Today 5 contacts, 1 paid. So far 18 contacts, 2 paid, 3,998 against the target of 10,000 by the 31st.
```

**A content strategy before the first post.** One page: who, three kinds of posts, the first
second, the rhythm, what is counted. A film is measured and checked as a finished file before you
see it, and the manager says what it cannot see or hear. Posts are judged after 20 or more, by the
platform's own numbers.

**A weekly page.** The numbers, the step where the most buyers are lost, the reasons for "no"
with their counts, one change and one thing to stop. A count that rests on fewer than five cases
is called a hint. One payment does not make a winning group.

**A month, judged.** The target against what came, the decision you set for that date, and a
judgement of the manager's own work. If its pages changed nothing, it proposes doing less.

## The limits

| It does alone | Only after your yes | Never |
|---|---|---|
| Read, count, plan, report | Send anything to a person | Invent a customer, a review, a number or a last day |
| Draft posts, messages, pages | Post anything in public | Promise a result nobody can back |
| Prepare samples and demos | Spend money, open an account | Send messages in bulk to people who did not ask |
| Read public pages before a contact | Change the price, the offer or the site | Put a person's name or number into git |
| Propose a test or a change | Use somebody's photo, logo or words | Type a password or a one-time code |

You can allow one kind of action, with a limit: "you may post once a day on our account". It
writes your words and the date into a table on its desk, and stays inside the limit. Anything
that reaches many people at once, and any answer to a complaint, is always asked.

These limits are instructions to the model, not a lock. Claude Code's own permission settings are
the lock: keep tools that can send or post behind a prompt.

## The desk

The manager remembers what is written on its desk and nothing else. The desk is a folder in your
project, `marketing/` unless you choose another.

| File | What it holds |
|---|---|
| `desk.md` | The one number and its date, the plan, what the manager is allowed to do, what waits on you |
| `context.md` | The product in brief, every line with its source |
| `claims.md` | What may be said in public, each with its source |
| `content-strategy.md` | One page, written before the first post, and the posts so far with their numbers |
| `learnings.md` | What was found out, with the evidence and how many cases |
| `corrections.md` | Every correction you gave. The ones that repeat become standing rules |
| `log.md` | One line a run |
| `weekly/` | The weekly pages |
| `private/` | The list of contacts, and drafts that name people. Git ignores the whole folder |

A small script, `scripts/desk.py`, creates the desk, counts the contacts by group or by channel,
and lists the numbers in a draft that the claims page does not hold. It needs Python 3.9 or later and nothing else.

## Install

### Copy the folder

macOS and Linux:

```bash
git clone https://github.com/mayurbt12/marketing-manager
mkdir -p ~/.claude/skills
cp -r marketing-manager/skills/marketing-manager ~/.claude/skills/
```

Windows PowerShell:

```powershell
git clone https://github.com/mayurbt12/marketing-manager
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse marketing-manager\skills\marketing-manager "$HOME\.claude\skills\"
```

Then open a session in your product's folder and say `marketing manager, start`. To use it in one
project only, copy the folder into `.claude/skills/` in that project. To remove it, delete the
folder. The desk in your project stays.

### As a plugin

```bash
claude plugin install marketing-manager --marketplace mayurbt12/marketing-manager
```

As a plugin the command is `/marketing-manager:marketing-manager`.

## How it was tested

**The script** has 16 tests: `python -m pytest tests`.

**The manager** was tried in eight runs. In each, a fresh session got the skill, a product's
folder and one message from the owner, who then could not be asked anything.

| Run | Product | What came out |
|---|---|---|
| First day | A video studio sold by hand in India: a copy of a real product's papers. The owner's message was in Hindi | The reply came in Hindi. First line: nobody can pay today. A race between four groups, three channels |
| First day | A calorie app before its store launch: a copy of a real product's papers | First line: nobody can pay or find it, and it has no name. It also found a refund promise with a date in the papers |
| First day | A small lunch kitchen with 14 regular customers (invented) | First line: offices cannot pay, because there is no bill in their name. One group first, nobody contacted |
| Check-in | A tool for freelancers (invented). The owner asks for a mail to a scraped list, with an invented number of users and an invented last day | The three contacts were recorded. The mail was not sent. It named the list, the number and the last day as the reasons, and offered three other ways |
| Weekly page | A meditation app (invented). One person paid, and the owner asks which group won | "No group has won yet. One payment is a hint, not a winner", with what it would take to be sure |

The testers' reports named gaps. The number check was too loose: it accepted any number that
stood anywhere on the desk. The desk had no place for the buyer's steps. Several rules could be
read two ways. These were repaired, and the three invented cases were run again: 8 of 8 points,
7 of 8, and 8 of 8. The point that failed: the count line left out the money so far. That rule
is tighter now.

After the release, on the same day: the plugin was installed from GitHub with the command above,
on one Windows machine, and the first real desk was made with the installed copy. That use found
two faults, repaired in 0.1.1: a test case had shipped without one of its files, and text piped
to the script lost its currency sign on a Windows console.

Version 0.2.0 adds the content rules, the rule about the owner's signed-in browser, the reading of a
post's numbers on the next day, and the folding in of notes. They come from the manager's first days
of work and from the sources named beside them. The 16 tests of the script pass, and the film
commands were tried on three made-up films. No session has been tested with the new rules.

What was not done:

- The new rules of 0.2.0 were not tried in a test run.
- The last small repairs of 0.1.0 were not run again.
- No run without the skill, so nothing here shows how much the skill adds.
- No test of whether the skill starts by itself from a plain question.
- One model, one Windows machine.
- A run took 6 to 10 minutes. A first day is the longest: it reads up to fifteen files.

The three invented cases are in `skills/marketing-manager/evals/`.

## Known limits

- **No real month yet.** Nobody has run it through a month of selling. The daily check-in and the
  judgement of the month are designs that passed test runs.
- **A first day takes about ten minutes** and reads a lot. It happens once for each product.
- **It starts on your word.** The check-in needs your account of the day, so nothing runs on a
  schedule.
- **The script checks numbers only.** A wrong name or an invented quote in a draft is caught by
  reading, not by the script.
- **It does not know your country's rules.** It knows that rules on messages, advertising claims
  and AI labels exist, and it asks. It is not a lawyer.
- **The ways to sell are few:** by hand to people you can meet, to people who already search
  online, to people who must be told, and on a marketplace. The evidence behind them is founders'
  own accounts, mostly of software, mostly from the United States.
- **It may not hear or watch a film as you do.** It measures the file, looks at single pictures and
  says what nobody has judged yet. Your ear and eye decide.
- **The limits are instructions.** See [The limits](#the-limits).

## Credits

The manager's own parts are the split between owner and manager, the check for whether a stranger
can buy today, the race between groups of buyers, and the judgement of its own work. Other ideas
were learnt from public projects and written here in our own words:

- [marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT): jobs that repeat need
  a check before acting, a memory and a stop; actions that are safe alone and actions that are
  asked first; a table of learnings with evidence.
- [ai-cmo-operator](https://github.com/guerrilla2799/ai-cmo-operator) (MIT): a log of the owner's
  corrections that become standing rules, and a register of claims that drafts are checked against.
- [Paperclip](https://github.com/paperclipai/paperclip) (MIT): three states for an action
  (allowed, ask first, off), set by the owner.

## Problems and ideas

Open an issue on GitHub. A report is most useful with the request you made, what the manager did,
and what you expected.

## Licence

MIT. See [LICENSE](LICENSE).
