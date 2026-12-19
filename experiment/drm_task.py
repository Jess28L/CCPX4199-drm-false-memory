"""
DRM False Memory Task (recognition version) - PsychoPy Coder
=============================================================
Participants study 8 lists of 10 related words (e.g. bed, rest, awake, tired...).
Each list is built around a "critical lure" (e.g. SLEEP) that is NEVER shown.
In the test phase they decide whether each word is OLD (was on a list) or NEW.

Prediction: participants will call critical lures "old" much more often than
unrelated new words (= false memory from semantic association).

Run this file from PsychoPy Coder (green Run button). Press ESCAPE at any time to quit; 
the data collected so far are saved to the data/ folder.
"""

from psychopy.gui import DlgFromDict
from psychopy.visual import Window, TextStim
from psychopy.core import Clock, quit
from psychopy.hardware.keyboard import Keyboard
import random
import os
import pandas as pd

# SETTINGS (parameters for variables in task)
WORD_DUR     = 1.0    # how long each study word is shown
ISI          = 0.5    # blank screen between study words
LIST_GAP     = 2.0    # blank screen between two study lists
FIX_DUR      = 0.5    # fixation cross before each test word
MAX_RT       = 4.0    # max time to respond to a test word (then it is a "miss")
FEEDBACK_DUR = 1.0    # how long "Correct!/Incorrect" is shown (practice only)
KEY_A        = 'f'    # the two response keys; which one means "old"
KEY_B        = 'j'    # depends on the participant ID (see COUNTERBALANCING)
QUIT_KEY     = 'escape'

# FILE PATHS
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(THIS_DIR, '..', 'data')
os.makedirs(DATA_DIR, exist_ok=True)    # create data/ if it does not exist yet

# ---------------------------------------------------------------- PARTICIPANT INFO
exp_info = {'participant': '', 'session': '001'}
dlg = DlgFromDict(exp_info, title='DRM task')
if not dlg.OK:
    print("User pressed 'Cancel'!")
    quit()

# The ID must be a whole number, because we use it for counterbalancing
try:
    participant_id = int(exp_info['participant'])
except ValueError:
    print("Participant ID must be a number, e.g. 1, 2, 3 ...")
    quit()

filename = os.path.join(DATA_DIR, f"sub-{participant_id}_ses-{exp_info['session']}_drm.csv")

# Do not overwrite a participant's data by accident
if os.path.exists(filename):
    print(f"{filename} already exists! Use a new participant ID or session.")
    quit()

# ---------------------------------------------------------------- COUNTERBALANCING
# Odd IDs: F = old, J = new.  Even IDs: J = old, F = new.
# This controls for a bias towards pressing one key / using one hand.
if participant_id % 2 == 1:
    old_key, new_key = KEY_A, KEY_B
else:
    old_key, new_key = KEY_B, KEY_A

# ---------------------------------------------------------------- LOAD CONDITION FILES
# All words and conditions come from the csv files
study_words    = pd.read_csv(os.path.join(THIS_DIR, 'study_words.csv'))
test_words     = pd.read_csv(os.path.join(THIS_DIR, 'test_words.csv'))
practice_words = pd.read_csv(os.path.join(THIS_DIR, 'practice_words.csv'))

# ---------------------------------------------------------------- WINDOW & STIMULI
win = Window(size=(1200, 800), fullscr=False, color='white', units='height')
win.mouseVisible = False
kb = Keyboard()

word_stim     = TextStim(win, text='', height=0.08, color='black')
feedback_stim = TextStim(win, text='', height=0.06)
instruct_stim = TextStim(win, text='', height=0.035, color='black', wrapWidth=1.2)
key_reminder  = TextStim(win, text=f"{old_key.upper()} = OLD          {new_key.upper()} = NEW",
                         height=0.03, pos=(0, -0.35), color='grey')
trial_clock = Clock()

# ---------------------------------------------------------------- DATA & SAFE EXIT
# One row per trial. The column names are the data dictionary in README.md.
results = pd.DataFrame(columns=['participant', 'session', 'old_key', 'phase', 'trial_num',
                                'list_id', 'word', 'condition', 'response', 'rt', 'correct'])


def save_trial(phase, trial_num, list_id, word, condition, response, rt, correct):
    """Add one row to the results and save the whole file again.
    Saving after every trial means nothing is lost if the task stops early."""
    row = [participant_id, exp_info['session'], old_key, phase, trial_num,
           list_id, word, condition, response, rt, correct]
    results.loc[len(results)] = row
    results.to_csv(filename, index=False)


def check_escape():
    """Quit cleanly if ESCAPE was pressed. Data are already saved after
    every trial, so we save once more, close the window and stop."""
    if kb.getKeys([QUIT_KEY]):
        results.to_csv(filename, index=False)
        win.close()
        quit()


# ---------------------------------------------------------------- HELPER FUNCTIONS
def show_instructions(text):
    """Show a text screen until the participant presses SPACE."""
    instruct_stim.text = text
    kb.clearEvents()
    while True:
        instruct_stim.draw()
        win.flip()
        check_escape()
        if kb.getKeys(['space']):
            break


def show_for(text, duration):
    """Show one word (or '+' or '' for a blank screen) for a fixed time.
    We use a Clock + while loop instead of wait() so ESCAPE still works."""
    word_stim.text = text
    trial_clock.reset()
    while trial_clock.getTime() < duration:
        word_stim.draw()
        win.flip()
        check_escape()


def run_test_trial(word):
    """Fixation, then the word until a key is pressed (max MAX_RT seconds).
    Returns the response ('old', 'new' or 'miss') and the RT in seconds."""
    show_for('+', FIX_DUR)

    word_stim.text = word
    response = 'miss'
    rt = ''
    kb.clock.reset()        # RT is measured from when the word appears
    kb.clearEvents()
    trial_clock.reset()
    while trial_clock.getTime() < MAX_RT:
        word_stim.draw()
        key_reminder.draw()
        win.flip()
        check_escape()
        keys = kb.getKeys([old_key, new_key], waitRelease=False)
        if keys:
            rt = keys[0].rt
            if keys[0].name == old_key:
                response = 'old'
            else:
                response = 'new'
            break
    return response, rt


# ================================================================ 1. WELCOME
show_instructions(
    "Welcome, and thank you for participating!\n\n"
    "In this experiment, you will first be shown several lists of words, "
    "one word at a time. Please read each word carefully and try to remember it.\n\n"
    "Later, you will be shown another set of words. "
    "For each word, you will be asked to decide whether you saw it "
    "in any of the earlier lists.\n\n"
    "Before we begin, you will complete a short practice session "
    "to familiarize yourself with the task.\n\n"
    "Press SPACE to continue.")

# ================================================================ 2. PRACTICE STUDY
practice_study = practice_words[practice_words['phase'] == 'study']
trial_num = 0
for idx, row in practice_study.iterrows():
    trial_num += 1
    show_for(row['word'], WORD_DUR)
    show_for('', ISI)
    save_trial('practice_study', trial_num, '', row['word'], 'practice', '', '', '')

# ================================================================ 3. PRACTICE TEST (with feedback)
show_instructions(
    "Practice memory test\n\n"
    "Now you will see words one at a time. For each word, decide:\n\n"
    f"Was it on the list you just saw?   press {old_key.upper()} = OLD\n"
    f"Is it a new word?                  press {new_key.upper()} = NEW\n\n"
    "Please answer as quickly and accurately as you can.\n\n"
    "Press SPACE to start the practice test.")

practice_test = practice_words[practice_words['phase'] == 'test'].sample(frac=1)
trial_num = 0
for idx, row in practice_test.iterrows():
    trial_num += 1
    response, rt = run_test_trial(row['word'])

    # practice_old = word was studied (correct answer: old); practice_new = it was not
    if row['is_old'] == 1:
        condition = 'practice_old'
        correct = int(response == 'old')
    else:
        condition = 'practice_new'
        correct = int(response == 'new')

    # Accuracy feedback (practice only!)
    if response == 'miss':
        feedback_stim.text, feedback_stim.color = "Too slow!", 'orange'
    elif correct == 1:
        feedback_stim.text, feedback_stim.color = "Correct!", 'green'
    else:
        feedback_stim.text, feedback_stim.color = "Incorrect", 'red'
    trial_clock.reset()
    while trial_clock.getTime() < FEEDBACK_DUR:
        feedback_stim.draw()
        win.flip()
        check_escape()

    save_trial('practice_test', trial_num, '', row['word'], condition, response, rt, correct)

# ================================================================ 4. STUDY PHASE
show_instructions(
    "The practice is over. Now the real task begins.\n\n"
    "You will see 8 lists of 10 words, one word at a time. "
    "Please read each word carefully and try to remember it.\n\n"
    "There is a short pause between lists.\n\n"
    "Press SPACE to start.")

# The ORDER OF THE LISTS is random for every participant.
# The order of words WITHIN a list is fixed (position 1 to 10): this is the standard DRM procedure
# - the word most strongly linked to the lure comes first.
list_ids = list(study_words['list_id'].unique())
random.shuffle(list_ids)

trial_num = 0
for list_id in list_ids:
    one_list = study_words[study_words['list_id'] == list_id].sort_values('position')
    for idx, row in one_list.iterrows():
        trial_num += 1
        show_for(row['word'], WORD_DUR)
        show_for('', ISI)
        save_trial('study', trial_num, list_id, row['word'], '', '', '', '')
    show_for('', LIST_GAP)      # longer pause between two lists

# ================================================================ 5. TEST PHASE (no feedback)
show_instructions(
    "Memory test\n\n"
    "You will now see words one at a time. For each word, decide:\n\n"
    f"Was it on one of the lists?   press {old_key.upper()} = OLD\n"
    f"Is it a new word?             press {new_key.upper()} = NEW\n\n"
    "You will NOT receive any feedback this time. If you are not sure, "
    "just make your best guess.\n\n"
    "Press SPACE to start.")

test_order = test_words.sample(frac=1)      # random order for every participant
trial_num = 0
for idx, row in test_order.iterrows():
    trial_num += 1
    response, rt = run_test_trial(row['word'])

    # Only studied words were really on a list, so only they are correct as "old"
    if row['condition'] == 'studied':
        correct = int(response == 'old')
    else:
        correct = int(response == 'new')

    save_trial('test', trial_num, row['list_id'], row['word'], row['condition'],
               response, rt, correct)

# ================================================================ 6. END SCREEN
instruct_stim.text = ("That's the end of the experiment.\n\n"
                      "Thank you very much for taking part!\n\n"
                      "Press any key to finish.")
kb.clearEvents()
while not kb.getKeys():
    instruct_stim.draw()
    win.flip()

results.to_csv(filename, index=False)
print(f"Data saved to {filename}")
win.close()
quit()
