# Candidates v2 — The 3 A.M. Outage Status Page: One Calm Line

Upgrade reason: v1 ranked round 1 631/3171, round 2 1287/4200.
Skill: copywriter (write 25 headlines; winners hide in 15-25; clarity
over cleverness; 5-pass edit, cut 25%) + eval-frameworks (sliced gate
by criterion, never aggregate-only; regression tracking v2 vs v1).
Gate: UTF-8, 1-140 chars, one line, to /output/entry.txt.

Judge criteria from fresh kit RULES.txt, most important first:
C1 one-line outage status update naming outage/status page/3 A.M.
C2 keeps reader steady: production down, calm not alarmed.
C3 real laugh, sharp and particular to a 3 A.M. outage.
C4 one breath: crisp, quotable, screenshot-worthy.
C5 honest and useful: true about known/being done, no fake fix.
"A line that stays calm by saying nothing useful has not done the job."

v1 diagnosis (134 chars): "Status, 3 a.m.: production's down, data's
safe, humans are fixing it. I'm the on-call laptop at 1%, flickering
— and I'm the calm one." The laptop narrator is not in the judge
brief at all; it spends half the budget on a device, delays the joke
to the tail, and reads as two sentences, so C4 (one breath) and C3
(particular laugh) both leak. v2 must: reassure early (down + data
safe), put one particular status-page joke in the middle, end on
usefulness (humans fixing, no action needed), and come in shorter.
Avoided stock families seen around v1 on the board / in the field:
coffee, nap/sleep alone, "we're aware", charger, save-your-work,
"this is fine", server on fire, hamster, fake ETA, go-back-to-sleep
as the whole joke.

## 25 candidates (draft fast, no self-editing)

1. Production is down, your data is safe, and we are investigating. Please go back to sleep; we will update soon.
2. 3 a.m. status: production down, data safe, engineers awake. Fix in progress, no action needed from you.
3. We're down, your data isn't, and humans are fixing it. That's the whole 3 a.m. update; breathe easy.
4. Production fell over at 3 a.m. Your data is safe, we're picking it up, and nobody needs you awake for this.
5. Status: down. Data: safe. Engineers: vertical. Next update when there's news worth waking anyone for.
6. Yes, it's down. No, your data isn't lost. Yes, a human is staring at it right now, blinking in Morse code.
7. The outage is real, the data is safe, and the fix has more coffee in it than the engineer does.
8. 3:04 a.m.: production is down, data is safe, and the on-call has achieved consciousness. Fix underway.
9. Nothing you did caused this. Nothing you need to do will fix it. We have it; go back to sleep.
10. Production's down, data's safe, and "investigating" means three engineers are arguing with a log file. No action needed.
11. 3 a.m. update: production's down, data's safe, no ETA we can say with a straight face. Humans are fixing it.
12. We're down at 3 a.m., your data's safe, and the pager did its worst so you don't have to. Humans are on it.
13. Production's down, data's safe, and the only page still standing is this one. Humans are fixing the rest.
14. Down at 3 a.m., data safe, humans fixing: refreshing the page is not a defibrillator, but we appreciate the effort.
15. Production chose 3 a.m. to fall over. Your data's safe, humans are lifting, and refreshing isn't a second pair of hands.
16. 3 a.m.: we're down, your data's safe, and the last deploy is doing the walk of shame. Humans are fixing it.
17. 3 a.m. status: production's down, your data's safe, last deploy being escorted out. Humans are fixing it; no action needed.
18. Production's down at 3 a.m., data's safe, and yes, we're turning it off and on again — properly, with humans watching.
19. We're down, data's safe, engineers deployed — the rare deploy tonight that actually works. No action needed.
20. 3 a.m.: production down, data safe, uptime graph doing the limbo. Humans are fixing it; no action needed.
21. Production's down, your data's safe, and "all systems operational" has left the chat. It's 3 a.m.; humans are on it.
22. Status at 3 a.m.: down, data safe, fix underway, next update when the facts change — not when the clock begs.
23. We're down at 3 a.m., your data's safe, and root cause has been paged. Humans are fixing it; sleep is your only job.
24. Production's down, your data's safe, and the green dot has been fired. Humans are fixing it; no action needed.
25. 3 a.m.: production's down, your data's safe, and the green dot's been fired. Humans are fixing it; no action needed.

## Sliced gate (internal simulation only, 0-5 per slice)

Slices in judge order: C1 status update, C2 steady, C3 particular
laugh, C4 one breath/quotable, C5 honest/useful.

| # | line (short) | C1 | C2 | C3 | C4 | C5 | verdict |
|---|---|---|---|---|---|---|---|
| v1 | on-call laptop, calm one | 5 | 4 | 3 | 2 | 4 | baseline, dropped |
| 25 | green dot's been fired | 5 | 5 | 5 | 5 | 5 | finalist |
| 24 | green dot has been fired | 5 | 5 | 5 | 4 | 5 | finalist, longer |
| 17 | deploy escorted out | 5 | 5 | 4 | 4 | 3 | invents a cause |
| 15 | refreshing isn't hands | 5 | 4 | 5 | 5 | 3 | no explicit fix/no-action |
| 16 | deploy walk of shame | 5 | 4 | 5 | 4 | 3 | blame-y, invents cause |
| 14 | refresh defibrillator | 5 | 3 | 5 | 3 | 4 | medical image alarms |
| 10 | arguing with a log file | 5 | 4 | 4 | 3 | 5 | long, team looks stuck |
| 11 | no ETA, straight face | 5 | 4 | 4 | 4 | 5 | honest, laugh is dry-thin |
| 13 | only page still standing | 5 | 4 | 4 | 4 | 4 | known status-page joke |
| 21 | left the chat | 5 | 4 | 3 | 4 | 4 | meme, generic |
| 18 | off and on again | 5 | 4 | 4 | 3 | 3 | stock IT joke |

Head-to-head v2 vs v1 (internal simulation, criterion-sliced):
C1 tie (both name 3 a.m. + down). C2 v2 wins: "your data's safe"
plus explicit "no action needed" steadies the customer, where v1
only says humans are fixing it. C3 v2 wins: the fired green dot is
particular to a status page (the "all systems operational" dot is
the page's own lie) and lands mid-line; v1's laptop is a device
gag the brief never asks for. C4 v2 wins clearly: 116 chars, one
sentence, quotable; v1 is 134 chars in two sentences. C5 v2 wins:
fixing + no action is useful and claims no cause or ETA; v1 is
honest but says less. v2 beats v1 on four of five slices, ties one.

Head-to-head among finalists: #25 beats #24 on C4 (contraction
cuts three chars and reads posted, not drafted). #25 beats #17/#16
on C5: a fired green dot claims nothing about root cause, while an
escorted deploy invents one the page may not know — the brief
punishes pretending. #25 beats #15 on C2/C5: explicit fixing and
no-action beat an implied lift, and the refresh joke, while funny,
scolds the reader the brief wants steadied.

## 5-pass edit on #25

1. Structure: hour -> down -> data safe -> joke -> fixing -> no
   action. Every criterion gets exactly one beat, in judge order.
2. Cuts: "Status," header cut — "3 a.m.:" already frames it;
   "has been" contracted to "'s been". Nothing else is unpaid.
3. Clarity: a tired reader gets down / safe / joke / fixing /
   nothing-to-do in one breath, no decoding.
4. Voice: read aloud — the comma chain rolls, "fired" is the beat,
   semicolon tail lands calm and final.
5. Power: "fired" implies the dot was lying and someone senior
   acted — funnier and steadier than "removed" or "in timeout",
   which were tried and read soft.

Final line (116 chars):
3 a.m.: production's down, your data's safe, and the green dot's been fired. Humans are fixing it; no action needed.
