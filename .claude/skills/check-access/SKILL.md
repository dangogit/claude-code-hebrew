---
name: check-access
description: Check the three fictional course access cases in this practice folder.
disable-model-invocation: true
---

Read access.py in the current project root. Only proceed if the file is a self-contained practice exercise with can_open, buggy_example and the own, other and guest cases. It may import sys for arguments, output and exit status. If it imports other modules, accesses files or services, runs other commands, or contains unrelated behavior, stop and report NOT RUN.

Run only this command once in the project root:

```sh
python3 -B access.py
```

Do not edit any files, change permissions, switch modes, or retry. If the command is blocked or unavailable, report NOT RUN and explain the cause.

Report the exact command, observed output and exit code in Hebrew. PASS requires an exit code of 0 and exactly these three output lines:

```text
PASS own
PASS other
PASS guest
```

Otherwise report FAIL and identify what differed. A passing result covers only the three toy cases. It does not show that a real service grants access correctly.
