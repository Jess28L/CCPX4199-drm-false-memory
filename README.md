# DRM False Memory Task: Remembering Words That Were Never Shown

This project is a small replication of the Deese–Roediger–McDermott (DRM) false memory paradigm, 
built in PsychoPy (Coder). Participants will study 8 lists of related words (e.g. *bed, rest, awake, tired, dream...*). 
Every list is built around a **critical lure** (e.g. *sleep*) that is never shown. In a recognition test, 
participants decide for each word whether it was on one of the lists (**old**) or not (**new**). 
The main measure is the proportion of "old" responses for studied words, critical lures and unrelated new words. 
A Python script cleans the trial-level data, summarizes it by condition and makes the figures. 
In a pilot sample of 4 participants, critical lures were called "old" on 70% of trials, 
compared with 19% for unrelated new words.

## Background

**Construct: false memory.**

A false memory is remembering something that never happened. In the DRM paradigm, 
studying many words that are all associated with one word activates that word in memory, even though it is never presented. 
At test, people often "recognize" the critical lure with as much confidence as words they actually saw.

**Why it matters.**

False memories show that memory is reconstructive, not a recording. This is important for eyewitness testimony, 
clinical interviews and everyday remembering. The DRM task is a simple, reliable way to produce and measure false memories in the lab.

**The paradigm.**

Roediger and McDermott (1995) revived Deese's (1959) word lists and showed that critical lures were falsely recognized about 
as often as studied words. Stadler, Roediger and McDermott (1999) published norms for 36 lists. This task uses 8 lists 
(*window, sweet, cold, rough, cup, sleep, anger, trash*), chosen from the 10 lists with the highest false-recognition rates in their Table 2A. 
We used the first 10 words of each list, in the published order.

## Hypothesis
Participants will respond "old" to **critical lures** (which were never shown) much more often than to **unrelated new words**, 
and nearly as often as to **studied words**.

## Task design

**Conditions:** there are three types of test words. Each participant sees all of them.

- **Studied** (16 trials): words that were on the study lists (the 1st and 8th word of each list). The correct answer is "old".
- **Critical lure** (8 trials): the theme word of each list, like *sleep*. It was never shown, so the correct answer is "new".
- **New** (16 trials): unrelated words that were never shown, like *tiger* or *violin*. The correct answer is "new".

**Blocks:** there is one practice block (4 study words, then 4 test trials) and one main block (80 study words, then 40 test trials).

**Participant flow (about 5 minutes):**

1. **Info dialog**: participant ID (a whole number) and session. No identifying information is collected.
2. **Instructions**, press SPACE to continue.
3. **Practice study**: 4 neutral words (each 1.0 s, then 0.5 s blank).
4. **Practice test**: 4 trials (2 old, 2 new) **with accuracy feedback**.
5. **Study phase**: 8 lists × 10 words = 80 words.
6. **Test phase**: 40 words in random order, **no feedback** (feedback would reveal that the lures were never shown).
7. **End screen**, press any key to finish.

**Trial sequence:**

```
Study trial:   [ word 1.0 s ] → [ blank 0.5 s ] → next word ... → [ blank 2.0 s between lists ]

Test trial:    [ + 0.5 s ] → [ word, until F or J is pressed (max 4.0 s) ] → next trial
                                    "F = OLD      J = NEW" reminder at the bottom
                                    
Practice test: [ + 0.5 s ] → [ word (max 4.0 s) ] → [ "Correct!" / "Incorrect" / "Too slow!" 1.0 s ]
```

**Screenshots** (taken with an odd participant ID, so F = old):

Instruction screens (left: welcome screen; right: practice test instructions with the key mapping):

<img src="results/figures/screenshot_welcome.png" width="45%"> <img src="results/figures/screenshot_practice_instructions.png" width="45%">

Trial screens (left: a study word; right: a test trial with the key reminder at the bottom):

<img src="results/figures/screenshot_study_trial.png" width="45%"> <img src="results/figures/screenshot_test_trial.png" width="45%">

**Response keys and counterbalancing:**

Participants press **F** or **J**. Odd participant IDs use F = old, J = new; even IDs use J = old, F = new. 
This balances any left/right hand bias across participants.

**Randomization:**

The order of the 8 study lists is shuffled for each participant. The order of words *within* a list is fixed 
(strongest associate first), as in the standard DRM procedure. The order of the 40 test words is also shuffled for each participant.

All words and conditions are read from the CSV files in `experiment/` (`study_words.csv`, `test_words.csv`, `practice_words.csv`); 
nothing is hard-coded in the script. All timings and keys are set at the top of `drm_task.py`.

## Repository structure

```
drm-false-memory/
├── README.md
├── requirements.txt
├── experiment/
│   ├── drm_task.py           # the PsychoPy experiment
│   ├── study_words.csv       # 8 lists x 10 words (list_id, position, word)
│   ├── test_words.csv        # 40 test words (word, condition, list_id)
│   └── practice_words.csv    # practice words (phase, word, is_old)
├── data/                     # one CSV per participant (raw trial-level data)
├── analysis/
│   └── analyze.py            # cleaning, summary table and figures
└── results/
    ├── tables/               # summary_by_condition.csv
    └── figures/              # the two result figures + four task screenshots
```

## Installation

- **Experiment:** [PsychoPy Standalone](https://www.psychopy.org/download.html), version **2026.2.3**. It comes with its own Python (3.11), so nothing else needs to be installed to run the task.
- **Analysis:** Python 3 (tested with Python 3.14) with pandas, numpy and matplotlib. From the main project folder (`drm-false-memory/`), install them with:

```bash
pip install -r requirements.txt
```

## How to run the experiment

1. Download or clone this repository.
2. Open PsychoPy and switch to the **Coder** view.
3. Open `experiment/drm_task.py` and click the green **Run** button.
4. In the dialog, enter a **participant** ID (a whole number; number participants 1, 2, 3, ... so that odd and even IDs are balanced) and keep the **session** as `001`. Click OK.
5. The data are saved automatically to `data/sub-<participant>_ses-<session>_drm.csv`, one row per trial. The file is saved after every trial.

Press **Escape** at any time to quit; the data collected so far are kept. If a data file with the same ID and session already exists, the script stops instead of overwriting it.

## Data dictionary

Each participant file has one row per trial (128 rows for a complete run: 4 practice study, 4 practice test, 80 study, 40 test).

| Column | Description |
|---|---|
| `participant` | Participant ID (whole number) |
| `session` | Session number (`001`) |
| `old_key` | The key this participant used for "old" (`f` for odd IDs, `j` for even IDs) |
| `phase` | `practice_study`, `practice_test`, `study` or `test` |
| `trial_num` | Trial number within the phase, starting at 1 |
| `list_id` | Study list the word belongs to, named after its critical lure (e.g. `sleep`); `none` for new words; empty for practice rows |
| `word` | The word shown on screen |
| `condition` | Test phase: `studied`, `critical_lure` or `new`. Practice test: `practice_old` or `practice_new`. Practice study: `practice`. Study phase: empty |
| `response` | `old`, `new`, or `miss` (no key pressed within 4 s); empty for study rows |
| `rt` | Reaction time in seconds, measured from word onset; empty for misses and study rows |
| `correct` | 1 = correct, 0 = incorrect ("old" is correct only for studied/practice-old words; "new" is correct for all others); empty for study rows |

## How to run the analysis

From the main project folder (`drm-false-memory/`), run:

```bash
python analysis/analyze.py
```

The script reads every CSV file in `data/` automatically, so new participants are included without changing the code.

**Cleaning rule:**
1. Keep only the main test phase (practice and study rows are dropped).
2. Drop misses (no response within 4 s).
3. Drop responses faster than 0.2 s, which are too fast to reflect a real memory decision.

In the current data (N = 4), 3 of 160 test trials were misses and no responses were faster than 0.2 s, leaving 157 trials.

**Measure:** for each participant and condition, P("old") = the proportion of trials answered "old". These per-participant values are then summarized across participants.

**Files produced:**

| File | Contents |
|---|---|
| `results/tables/summary_by_condition.csv` | n participants, mean, SD and SE of P("old") for each condition |
| `results/figures/fig1_main_effect.png` | Main effect: mean P("old") by condition with SE error bars and individual participants |
| `results/figures/fig2_rt_distribution.png` | Distribution of reaction times by condition (boxplot) |

## Results

Pilot sample: N = 4 (participants 1 and 3 used F = old; participants 2 and 4 used J = old).

| Condition | n | Mean P("old") | SD | SE |
|---|---|---|---|---|
| Studied | 4 | 0.859 | 0.129 | 0.064 |
| Critical lure | 4 | 0.696 | 0.186 | 0.093 |
| New | 4 | 0.192 | 0.156 | 0.078 |

### Figure 1: Main effect

![Proportion of "old" responses by item type](results/figures/fig1_main_effect.png)

Critical lures were called "old" on about 70% of trials, even though they were never shown, compared with only about 19% for unrelated new words. 
This supports the hypothesis: semantic association with the studied lists produced false recognition of the lures. False recognition of lures 
came close to correct recognition of studied words (86%), and every participant showed more "old" responses to lures than to new words.

### Figure 2: Distribution of reaction times

![Distribution of reaction times by item type](results/figures/fig2_rt_distribution.png)

Figure 2 shows the distribution of reaction times, our second behavioral measure (the distribution of P("old") across participants is shown by 
the individual points in Figure 1). Studied words were judged fastest (median ≈ 0.89 s), while critical lures (≈ 1.08 s) and new words (≈ 1.13 s) 
took longer. Critical lures had the widest spread of reaction times, which suggests participants were often less certain about them, even when they called them "old".

## Limitations

- The sample is very small (N = 4), so the results are descriptive and should not be generalized.
- There is no "control lure" condition (lures of lists that were not studied), so the familiarity of the lure words themselves is not fully controlled.

## References

- Deese, J. (1959). On the prediction of occurrence of particular verbal intrusions in immediate recall. *Journal of Experimental Psychology, 58*, 17–22.
- Roediger, H. L., III, & McDermott, K. B. (1995). Creating false memories: Remembering words not presented in lists. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 21*(4), 803–814.
- Stadler, M. A., Roediger, H. L., III, & McDermott, K. B. (1999). Norms for word lists that create false memories. *Memory & Cognition, 27*(3), 494–500.
