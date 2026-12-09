# Inside the Lines: Conformal PID on the S&P 500

A single-file presentation site for DATA 643. Open `index.html` in Chrome (double-click it). No internet is needed: no CDNs, no fonts to download, no data files.

## Keys

| Key | What it does |
|---|---|
| → / Space / PageDown | next reveal, then next screen |
| ← / PageUp | back |
| N | presenter notes (talking points + time budget) |
| T | start / show the running timer |
| C | switch color theme: fog (default) → white → mint. Remembered between visits |
| F | full screen |
| D | "Next day" on the feedback-loop screen |
| 1–4 | open flash card Q1–Q4 on the "My questions" screen |
| Esc | close a flash card |
| Home | back to the title |

Mouse: hover (or click) any **yellow-underlined word** to see a picture-definition. Every word you have met so far is collected in the bottom bar, and those chips can be hovered too. The tabs at the top jump to any screen.

## Screens (about 12–13 minutes; trim to fit 8–10)

The talk has three parts. A divider on the tabs marks each part, and on the last reveal of each screen the bottom bar shows "NEXT → …" as a bridge line to say out loud.

**Part 1 · The problem**
1. Title (0:30)
2. The problem: the quote, three words (SPY, return, 90% confidence), the paper's data vs my data (1:30)
3. Old way: how the ±1.40% is made, and how it broke in 2020 and 2022 (1:30)

**Part 2 · The paper**
4. The paper: the idea, plus a timeline with hover pictures (1:00)
5. Claims: what the authors promise (1:00)
6. Feedback loop: how P corrects itself (+0.18 / −0.02, ratio 9 : 1) (1:30)
7. Methods: Fixed, ACI, P, PI, PID, P + GARCH, with strengths and limitations; which ones are in the paper (1:30)

**Part 3 · My test**
8. Fixes & gaps: what the paper fixed in ACI, and the four gaps it left, each linked to a question (1:00)
9. My questions: test setup plus four flash cards (3:00)
10. Take-home: three numbers, which method is best, strengths and weaknesses (0:45)

## Checking it

```
python -m pip install playwright      # once
python tools/check.py
```

This opens the page in your installed Chrome at 1920×1080 and 1366×768, screenshots every screen, reveal step and flash card into `checks/`, and reports console errors and network requests (both should be "none").

## Before class

- Replace `[Your Name]` on the title screen (search `index.html` for `[Your Name]`).
- Confirm in your notebook that the fixed ±1.40% is the 90% quantile of |daily return| over 2015–2018 (screen 4 describes it that way).
