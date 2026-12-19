# DRM False Memory Task - data summary and figures
# Run from the project folder:   python analysis/analyze.py

import os
import glob
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Paths relative to this script, so it works on any computer
THIS_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(THIS_DIR, '..', 'data')
RESULTS_DIR = os.path.join(THIS_DIR, '..', 'results')
os.makedirs(os.path.join(RESULTS_DIR, 'tables'), exist_ok=True)
os.makedirs(os.path.join(RESULTS_DIR, 'figures'), exist_ok=True)

CONDITIONS = ['studied', 'critical_lure', 'new']
LABELS = ['Studied', 'Critical lure', 'New']

# 1. Load every participant file into one table
all_data = []
for f in glob.glob(os.path.join(DATA_DIR, '*.csv')):
    all_data.append(pd.read_csv(f))
df = pd.concat(all_data)

# 2. Clean: keep test trials only, drop misses, drop RTs faster than 0.2 s
df = df[df['phase'] == 'test']
df = df[df['response'] != 'miss']
df = df[df['rt'] >= 0.2]
df['said_old'] = np.where(df['response'] == 'old', 1, 0)

# 3. Proportion of "old" responses for each participant in each condition
per_subject = df.groupby(['participant', 'condition'])['said_old'].mean().reset_index()

# 4. Summary table: n, mean, SD and SE for each condition
rows = []
for cond in CONDITIONS:
    values = per_subject[per_subject['condition'] == cond]['said_old']
    rows.append([cond, len(values), values.mean(), values.std(), values.std() / np.sqrt(len(values))])
summary = pd.DataFrame(rows, columns=['condition', 'n', 'mean_p_old', 'sd_p_old', 'se_p_old']).round(3)
summary.to_csv(os.path.join(RESULTS_DIR, 'tables', 'summary_by_condition.csv'), index=False)
print(summary)

# 5. Figure 1: mean P("old") with SE error bars, plus one dot per participant
plt.bar(LABELS, summary['mean_p_old'], yerr=summary['se_p_old'], capsize=6,
        color='lightgrey', edgecolor='black', label='Mean ± SE')
for i in range(3):
    values = per_subject[per_subject['condition'] == CONDITIONS[i]]['said_old']
    # dots go to the right of the bar centre, each participant a little further right,
    # so participants with the same score do not hide each other
    x_dots = []
    for j in range(len(values)):
        x_dots.append(i + 0.15 + 0.06 * j)
    plt.scatter(x_dots, values, color='black', label='Participants' if i == 0 else None)
plt.xlabel('Test item type')
plt.ylabel('P("old" response) (proportion)')
plt.title('Proportion of "old" responses by item type')
plt.legend()
plt.savefig(os.path.join(RESULTS_DIR, 'figures', 'fig1_main_effect.png'))
plt.close()

# 6. Figure 2: distribution of reaction times for each item type (boxplot)
rt_groups = []
for cond in CONDITIONS:
    rt_groups.append(df[df['condition'] == cond]['rt'])   # all RTs for this item type
plt.boxplot(rt_groups)
plt.plot([], [], color='C1', label='Median')   # empty line, only used for the legend
plt.legend()
plt.xticks([1, 2, 3], LABELS)          # boxplot puts the boxes at x = 1, 2, 3
plt.xlabel('Test item type')
plt.ylabel('Reaction time (seconds)')
plt.title('Distribution of reaction times by item type')
plt.savefig(os.path.join(RESULTS_DIR, 'figures', 'fig2_rt_distribution.png'))
plt.close()