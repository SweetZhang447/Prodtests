---
title: "Swarm test 2: Claude Opus 5.5 -> GPT models"
model: claude-opus-5-5
input: full_diff
showToolCalls: true
maxBudgetPerRun: 2.00
tools:
  - browse_code
  - git_tools
  - modify_pr
include:
  - "swarm_test/**"
---

Use an agent swarm of 3 parallel sub-agents, launched in a single turn, to review the changed files in this PR:

1. `gpt-6-luna`: check error handling and None/empty-input edge cases.
2. `gpt-6-sol`: check arithmetic, rounding, and off-by-one bugs.
3. `gpt-6-2-sol`: check resource leaks and unsafe file/IO handling.

Do not review the code yourself before the sub-agents return. Once all 3 return, verify their findings and submit ONE PR review using `github_pr_review` (`event: COMMENT`) with inline comments on the confirmed buggy lines. Start each comment with the sub-agent model that caught it, e.g. `[gpt-6-luna]`. Conclude with `success`.
