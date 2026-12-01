---
title: "Swarm test 3: Kimi K3.1 Pro (OSS) -> Claude + GPT + OSS"
model: kimi-k3-1-pro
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

1. `claude-sonnet-5-5`: check error handling and None/empty-input edge cases.
2. `gpt-6-luna`: check arithmetic, rounding, and off-by-one bugs.
3. `glm-5-3-flash`: check resource leaks and unsafe file/IO handling.

Do not review the code yourself before the sub-agents return. Once all 3 return, verify their findings and submit ONE PR review using `github_pr_review` (`event: COMMENT`) with inline comments on the confirmed buggy lines. Start each comment with the sub-agent model that caught it, e.g. `[claude-sonnet-5-5]`. Conclude with `success`.
