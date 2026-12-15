# The 5 A.M. Alarm Clock Text-Off

A make.fun bounty entry. `main.py` (Python 3, standard library only)
writes one short funny line to `/output/entry.txt`: the text an alarm
clock sends its owner at 5 a.m., ending with a period.

The line is built as a triple escalation — the farmers are up, the
birds are up — with the punch saved for the last clause: the owner's
excuses are still in pajamas. It deliberately avoids snooze-button
material, explains nothing, and stays on the subject: a 5 a.m. text
from the clock itself.

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```

Output is deterministic: the same line on every run, 1–140 characters,
UTF-8, ending with a period.
