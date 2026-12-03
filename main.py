"""One-line office joke entry for make.fun's One-Line Office Joke Laugh-Off.

Winner (82 characters, one line, no trailing newline written):

    I commuted two hours to sit on a video call with people in the building next door.

Candidates (7, all written for this bounty, judged head-to-head in the
order of the judge's criteria: 1 office life at the centre, 2 real laugh
on first read, 3 fresh twist, 4 one tight line, 5 lands for anyone who has
sat in an open-plan office this year):

  1. (121 chars) "I asked my manager for a raise and got a standing desk,
     so now I can watch my career go nowhere from a healthier posture."
     [seed candidate from the earlier analysis]
  2. (113 chars) "Our office went hot-desking, so now I have no desk, no
     drawer, and a daily relationship with a stranger's crumbs."
  3. (124 chars) "My manager scheduled a meeting to discuss why we have
     too many meetings, and it ran over into the meeting about the
     meeting."
  4. (107 chars) "The office plants died, so HR replaced them with a
     poster of a plant and called it our wellness initiative."
  5. (82 chars) "I commuted two hours to sit on a video call with people
     in the building next door."  [WINNER]
  6. (115 chars) "My deadline moved so many times I started treating it
     like a colleague: I nod at it and do nothing until it shouts."
  7. (86 chars) "We got a new open-plan office, so now my performance
     review happens in surround sound."

Head-to-head: winner (#5) vs each other candidate, criteria in order,
first differing criterion decides unless a later one differs by much more:

  vs #1 (seed): both pass criterion 1 (manager / commute at the centre).
  Criterion 2 is close, both earn a laugh, but #5's absurdity lands as a
  snort on first read while #1's is a wry smile. Criterion 3 decides it:
  #1's core, "my career is going nowhere", is a familiar gag and only the
  standing-desk dressing is new, while #5's twist, commuting to video-call
  people next door, is a situation a practised reader has not met as a
  punchline. Criterion 4 backs it up: 82 chars vs 121, every word in #5
  works. Winner: #5.
  vs #2: #2 is funny and current (hot-desking), but "a daily relationship
  with a stranger's crumbs" needs a beat to land (criterion 2) and the
  three-item list loosens the line (criterion 4). #5 lands instantly and
  is tighter. Winner: #5.
  vs #3: #3 fails criterion 3 outright: a meeting about too many meetings
  is the recycled meeting punchline the brief explicitly warns against.
  #5 wins on freshness alone. Winner: #5.
  vs #4: the closest fight after #1. #4 is fresh (poster-as-wellness) and
  tight, but its laugh depends on HR-satire insiders, while #5's situation
  is instantly recognised by anyone in a hybrid office (criterion 5), and
  #5 is tighter (82 vs 107). Winner: #5, narrowly.
  vs #6: #6's personified deadline is clever, but its setup runs long
  (criterion 4) and the punchline "until it shouts" is softer than #5's
  closing image (criterion 2). Winner: #5.
  vs #7: #7 is tight (86 chars) and fresh, a strong contender, but it is
  a single-image gag, while #5 is a lived absurdity: the commute itself
  becomes the joke, and it speaks to everyone who has done the hybrid
  commute this year (criteria 2 and 5). Winner: #5.

Second-pass revision notes (word-by-word re-check against the judge brief):
  - "I commuted two hours" kept over "I spent two hours commuting":
    shorter, and "commuted" puts the commute at the centre (criterion 1).
  - "two hours" kept over "90 minutes": rounder, funnier, one word fewer.
  - "to sit on a video call" kept over "to join a video call": "sit on"
    carries the physical-presence irony, the whole point of the joke.
  - "with people" kept over "with my team": "people" keeps it universal
    (criterion 5) and slightly stranger, which is funnier than naming a
    team the reader already expects.
  - "in the building next door" kept over "across the street": tighter,
    and "next door" makes the absurdity sharper (they are metres away).
  - Adding "again" at the end was considered and rejected: it explains
    the joke instead of letting the image land (criterion 4 forbids an
    explained punchline).
  - Adding "for work" anywhere was considered and rejected: redundant,
    every word must work.
  - No em dash anywhere; no printer, meeting or Monday material; no
    shock value; single line, 82 characters, inside the 1-200 gate.
  - Revision pass (second message): re-read every candidate count against
    the brief once more after the first draft; no wording changed, because
    each word already earned its place, and the head-to-head verdicts
    above were re-checked in criterion order before locking #5 in.

The program writes exactly this one line as bytes, with no trailing
newline, to entry.txt under $MAKEFUN_OUTPUT_DIR (default /output), and
chmods only the file itself (0644). It never chmods any directory: on the
grader /output is root-owned and the program runs non-root, so chmodding
the directory would fail with EPERM and exit 1.
"""

import os

JOKE = "I commuted two hours to sit on a video call with people in the building next door."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE
    assert 1 <= len(text) <= 200, "joke must be 1-200 characters"
    assert "\n" not in text and "\r" not in text, "joke must be one line"
    assert text.strip(), "joke must not be only whitespace"
    assert "\u2014" not in text, "no em dash allowed"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
