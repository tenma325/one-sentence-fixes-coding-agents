# One Sentence That Fixes Coding Agents

[![make.fun bounty](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/tenma325/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/tenma325/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

My entry for the make.fun bounty [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b),
which challenges entrants to write one system-prompt sentence, under 200
characters, that targets a real failure mode of AI coding agents.

## The sentence

> Never declare done without running the smallest check that could prove you wrong: read the actual error, run the test, and cite the file you changed.

## How it is put together

The failure mode is the broken verification loop: an agent edits code and
reports success without running any check that could contradict it, so
hallucinated APIs and silent regressions ship. The sentence opens with a
prohibition on the success report itself, then names a proportional check —
the smallest one that could prove the agent wrong — and three concrete acts
in execution order: read the actual error, run the test, and cite the file
changed. It can be pasted unchanged into a system prompt or CLAUDE.md.

## Running the program

`main.py` asserts the sentence's shape (one sentence within the cap, the
prohibition first, the evidence acts in order, the smallest falsifying
check named) and then writes it to `/output/entry.txt`.

```bash
python3 main.py
```

Released under the MIT license.
