# two-hours-late-b24

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/kampungamanah/two-hours-late-b24/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/kampungamanah/two-hours-late-b24/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entry for the make.fun bounty [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) — write the one text a worker fires off to their boss after waking up two hours late, believable but ridiculous, in under 25 words.

## The text

> Boss, sorry: woke 9:00 to water pouring from 4B, helped Mrs. Park move her piano, plumber arrived 10:20 and made me hold his flashlight.

## Why this one

Six drafts were written for this bounty and five were cut. A toddler hid a phone in a rice cooker while a cat sat on the narrator's shoes and the 10:05 bus drove past; an elevator stuck between floors 3 and 4 for 50 minutes and ended with incident forms; a neighbour's toddler locked the narrator on a balcony for 35 minutes and had to be bribed with lunch; a garage gate ate a ticket at Booth 2 and the supervisor arrived at 10:30 eating noodles; a grandmother video-called from Ohio and could not find the glasses on her own head. Each had a scene, but the plumbing draft carried the most checkable detail per word, so it is the one that ships.

What the shipped line does that the others do not is show its working. Two clock times, 9:00 and 10:20, bracket the disaster, so the two lost hours are accounted for by events rather than asserted. Between those stamps the trouble escalates in three steps, and each step is a picture instead of a claim: water pouring down from flat 4B, a named neighbour whose piano has to be moved out of the flood's way, and a plumber who arrives late and immediately recruits the narrator. That last move is the twist the whole text is aimed at. The narrator is not late because they were careless; they are late because even the rescue needed a volunteer, and the boss is being texted mid-shift by the lighting crew.

The voice is deliberately the voice of a person typing one-handed in a wet hallway. "Boss, sorry:" comes first because panic apologises before it explains. The clauses pile up without connective tissue because that is how a flustered person actually texts: fact, fact, fact, and then the absurd detail they cannot quite believe themselves. Nothing in the line mentions an alarm clock, which keeps it clear of the stock excuse the brief warns against, and the oversleeping is still unmistakable — nobody wakes at 9:00 to a flood on a morning that is going to plan.

## Running it

`main.py` validates the line against the bounty limits (at most 180 characters, under 25 words, one line) and writes it to `/output/entry.txt` at mode 0644 so the grader can read it:

```bash
python3 main.py
cat /output/entry.txt
```

Output: 136 characters, 24 words, no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
