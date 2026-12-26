"""Summarize either replay's stdout after a successful run."""
import json
import sys
from collections import Counter
from pathlib import Path

groups = ['037 038', '086', '104', '116', '157', '181 184', '239']
grid = Path(__file__).with_name('grid.csv').read_text().splitlines()
for line in grid:
    if input() != line:
        raise ValueError('development grid differs')
files = {}
for line in sys.stdin:
    name, data = line.split(' ', 1)
    files[name] = json.loads(data)
assert len(files) == 36


def pool(names, hz):
    counts = Counter()
    for name in names:
        for k, value in files[name].items():
            if isinstance(value, dict):
                counts.update({k + '_' + metric: v for metric, v in value.items()})
            else:
                counts[k] += value
    for method in ('gap_', 'level_'):
        hits = counts[method+'hits']
        late = counts[method+'late']
        assert counts[method+'alarms'] == hits + late + counts[method+'false']
        assert counts['rows'] == hits + late + counts[method+'ungrouped'] + counts[method+'missing']
        counts[method+'only'] = hits - counts['both']
        counts[method+'per_hour'] = counts[method+'false'] * 3600 * hz / counts['samples']
    counts['seconds'] = counts['samples']/hz
    counts['gain_pp'] = 100*(counts['level_hits']-counts['gap_hits'])/counts['rows']
    return counts


dev = pool([n for n in files if n.startswith('sw140')], 60000)
may = pool([n for n in files if n.startswith('sw143')], 60000)
remote = {n for n in files if n.startswith('CETI')}
far = pool(remote, 96000)
cap = int(next(line for line in grid if line.startswith('gap,16,')).split(',')[3])
budget = cap * 3600 / dev['seconds']
print('Budget per hour', budget)
for panel, result in [('Dev', dev), ('May 23', may), ('Remote', far)]:
    print(panel, json.dumps(result, sort_keys=True))
    if panel != 'Dev':
        print('Level rejected:', result['gain_pp'] <= 0 or
              result['level_per_hour'] > min(result['gap_per_hour'], budget),
              'Gap over budget:', result['gap_per_hour'] > budget)
for group in groups:
    names = {'CETI23-'+s for s in group.split()}
    item, rest = pool(names, 96000), pool(remote-names, 96000)
    print(group, 'rows, Gap and Level hits, Gap and Level unmatched, omitted gain pp:',
          *(item[k] for k in ['rows', 'gap_hits', 'level_hits', 'gap_false', 'level_false']),
          round(rest['gain_pp'], 3))
