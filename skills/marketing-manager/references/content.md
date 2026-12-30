# Content: posts, films and pictures

Content shows that the product works, and in time it helps people find it. It is slow
(`references/ways-to-sell.md`), so it runs beside selling by hand, not in its place. These rules
hold for any product and any platform. Where each one comes from is at the end of the page.

## 1. The strategy is written before the first post

Nothing goes out until the desk holds `content-strategy.md`: one page, with the owner's yes and its
date. When the owner wants a post today and the page is missing, write the page first and give them
both together. It is one page, not a project.

Write it from `context.md` and `learnings.md`. Mark what you propose as a proposal.

```
# Content strategy

**The owner's yes:** <date, and their words>

**Who:** <one group of buyers, the one the plan goes after first, and where they already look>
**After a post they should:** <one thing, such as open the page and try it>

| Kind of post | What it shows | Why this buyer stops for it |
|---|---|---|
| 1. <such as: a finished result> | | |
| 2. <such as: how it is made> | | |
| 3. <such as: the answer to a common doubt> | | |

**The first second:** <what is seen and read first, for each kind>
**The rhythm:** <how many a week, which days, which channels. One the owner can keep for months>
**What is counted:** <the share that stayed past the opening; visits, sign-ups and payments from posts>
**Judged after:** <20 posts or more>, about <date>

## Posts so far

| Out on (date, hour) | Kind | Channel | Read on (date, hour) | Views | Stayed past the opening | Visits, sign-ups, paid |
|---|---|---|---|---|---|---|
```

- **Three kinds,** no more to begin with. Fewer get dull. With more, each kind has too few posts to
  learn from.
- **A rhythm that lasts** beats a full first week. Three posts a week for months teach more than
  daily posts that stop.

## 2. Look at the best before you build

Before the first piece of each kind, look at three to five of the best in the field: companies that
sell something like it, or that sell to the same buyer. For each, note:

- what is seen and read in the first second;
- the order of what follows, and when the product appears;
- how long it is, how many words are spoken, and how many stand on the screen.

Write one line on what to learn from them, and build after that. Take the order and the pace, never
the pictures, the words or the sound.

## 3. Build it so that a stranger stays

- **The first second must hold.** Begin with the result, or with something happening. A logo, a
  greeting or a slow title in front of it loses people who do not know the name yet.
- **Show the product, or what comes out of it.** A piece that only talks about the product is not
  finished.
- **Few words.** One message for each piece, on the screen and in the voice. When a voice has to
  hurry, take words out. Do not speed it up, and do not stretch it to fill time.
- **Only what the claims page backs.** Run `desk.py claims` on the words that are spoken, the words
  on the screen and the caption together.

## 4. Check the finished file before the owner sees it

The finished file is the one that would be posted, not the parts it was made from. Check it again
after every change, however small. `ffmpeg` and `ffprobe` are free tools for the measuring. Where
they are missing, ask before you install them, or say that nothing was measured.

| Check | How |
|---|---|
| **There is sound** | `ffmpeg -hide_banner -i FILE -vn -af volumedetect -f null -`. A `max_volume` near -91 dB is silence. "Output file does not contain any stream" means there is no sound track. A sound track can be there and still be silent, so measure it |
| **It is loud enough** | Compare its `mean_volume` and `max_volume` with a film the owner found right |
| **Shape and length** | `ffprobe -v error -show_entries stream=codec_type,width,height,duration -of compact FILE`, against what the platform accepts today. Sound and picture should be equally long |
| **The picture** | `ffmpeg -i FILE -vf "fps=1,scale=270:-1,tile=6x5" -frames:v 1 frames.png` puts the first 30 seconds on one sheet, one picture a second. Look for cut-off text, spelling, empty frames, and text where the platform puts its own buttons |
| **The words** | Turn the finished file's sound into text, if there is a tool for it, and compare it with the script |

Then hand it over like this:

- **Say what you cannot perceive.** You may be unable to hear, and you see single pictures, not
  movement. Say what was measured and what nobody has judged yet: "The sound is there and as loud
  as the last film. Nobody has listened to the voice."
- **Give two versions when taste decides,** such as a voice, a look or an opening. They differ in
  that one thing. Say which one you would take, and why.

## 5. Our own work, and labelled

- **Original only.** No piece, picture, music or text of somebody else's, also not with a small
  change or a credit. Bought or free material needs a licence that allows business use: note the
  licence beside the draft.
- **Label what AI made** where the platform or the law asks for it: above all people, places,
  events and voices that look or sound real. Read the platform's rule on the day of posting. If its
  form offers no label, tell the owner and propose a line in the caption.

## 6. Judge after tens of posts, not after one

- **One post proves nothing,** good or bad. Under 20 posts, every pattern is a hint. A mistake is
  different: wrong words or missing sound are put right at once, with the owner's yes.
- **Use the platform's own numbers, and give the counts.** "31 of 80 stayed past the opening", not
  "39 percent". Compare a post with our own earlier ones of the same kind and the same age, not
  with another company's.
- **Read them in the buyer's order:** did people stay, did they visit, did they sign up, did they
  pay? Views without visits are not a success.
- **On the day named in the strategy,** propose to keep the kind that did best, to drop the weakest,
  and to try one new kind. The owner decides. The next judgement comes after as many posts again.

How and when a post's numbers are read is in `references/check-in.md`.

## Where each rule comes from, and what that is worth

The pages were read in December 2026. "From use" means a fault or a correction in this manager's own
first days of work: few cases, and no proof that the rule holds everywhere.

| Rule | Source | What it is worth |
|---|---|---|
| A written strategy first | 65% of the most successful business marketers had one in writing, and 14% of the least successful ([Content Marketing Institute, 2019, page 12 of the file](https://eu-assets.contentstack.com/v3/assets/blt663d10211b43b0ca/blt629ee74a2bd42f39/67ee49f33ab278bc34561bd6/2019_B2B_Research_Final.pdf)) | A survey in North America. They judged their own success, and the two may only go together |
| Three kinds of posts | Three to five is the usual advice ([Later](https://later.com/blog/content-pillars-social-strategy/), [Sprout Social](https://sproutsocial.com/insights/social-media-content-pillars/)) | Advice, not a measurement. We take the lowest number because the owner is often alone |
| A rhythm that lasts | Over 26 weeks, accounts that posted in 20 or more of them got about five times the reactions per post of those that posted in 4 or fewer ([Buffer](https://buffer.com/resources/consistent-posting-study)) | More than 100,000 users of one tool. The two go together; which causes which is not shown |
| Look at the best first | From use | A film was built first and compared afterwards, and had to be built again |
| The first second holds | Instagram counts who leaves in the first 3 seconds ([Meta](https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights/)). YouTube counts who stays past "the initial seconds" of a Short ([YouTube](https://support.google.com/youtube/answer/12220281?hl=en)) | It shows that the platforms measure the opening. "One second" is our own, stricter rule |
| Show the product; few words | "Introduce your brand or product from the start"; "keep messaging and language focused and simple" ([Google](https://support.google.com/google-ads/answer/14783551?hl=en)) | Written for paid video ads, by the company that sells them |
| Check the finished file; say what you cannot perceive; two versions | From use. The commands were tried with ffmpeg 8.1 on films with sound, with a silent track and with none | A silent film was handed over because only its parts had been checked |
| Original only | Instagram does not recommend accounts that repeatedly post other people's work, and shows the original in place of a copy ([Instagram](https://creators.instagram.com/blog/recommendations-and-originality)) | One platform's rule. Copyright law applies besides |
| Label what AI made | YouTube requires creators to disclose realistic content that AI made or meaningfully changed ([YouTube](https://support.google.com/youtube/answer/14328491?hl=en)) | One platform's rule, and such rules change |
| Judge after tens of posts | Duolingo's first big success on TikTok was its 39th post ([a student journal, citing another article](https://www.elon.edu/u/academics/communications/journal/archive/spring-2024/spring-2024-sadie-wiswall/)). YouTube compares a video's hold on its viewers with that of the 10 latest of similar length ([YouTube](https://support.google.com/youtube/answer/12220281?hl=en)) | One famous case, told second-hand. The number 20 is our own choice |
