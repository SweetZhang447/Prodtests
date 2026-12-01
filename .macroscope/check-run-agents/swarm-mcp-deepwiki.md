---
title: "Swarm test 4: Opus 5.5 -> OSS sub-agents + DeepWiki MCP"
model: claude-opus-5-5
input: full_diff
showToolCalls: true
maxBudgetPerRun: 2.00
tools:
  - mcp
  - browse_code
  - git_tools
  - modify_pr
include:
  - "swarm_mcp_test/**"
---

This check tests whether sub-agents can use the workspace's DeepWiki MCP connector.

Do NOT call any MCP tool yourself. Launch an agent swarm of 3 parallel sub-agents in a single turn. Each sub-agent MUST use the DeepWiki MCP tool `ask_question` to check upstream behavior before reporting, and must include in its report the exact DeepWiki question it asked and the repo it asked about:

1. `glm-5-3-flash`: review the `requests` usage in the changed files. Ask DeepWiki about `psf/requests`: what is the default timeout for `requests.get`, and does `requests.get` raise on HTTP 4xx/5xx responses by default?
2. `qwen-3-8-max`: review the `datetime` usage in the changed files. Ask DeepWiki about `python/cpython`: is `datetime.utcnow()` deprecated, and does it return a timezone-aware datetime?
3. `gpt-6-luna`: review the `json` and file usage in the changed files. Ask DeepWiki about `python/cpython`: what does `json.loads` raise on invalid input, and what encoding does `open()` use when none is given?

Once all 3 return, check their findings against the code and submit ONE PR review using `github_pr_review` (`event: COMMENT`) with inline comments on the confirmed buggy lines. Start each comment with the sub-agent model that caught it, e.g. `[glm-5-3-flash]`, and end it with `(DeepWiki: <repo>)`. In your check run summary, list for each sub-agent whether it successfully called DeepWiki. Conclude with `success`.
