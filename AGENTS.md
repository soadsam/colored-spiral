# GitHub pull request ownership

This is the repository owner's standing rule for every GitHub repository they own or manage.

- Agent threads may implement authorized work, create branches, commit, push a feature branch, open/update a PR, and collect evidence. Agent threads must never merge any PR, including their own work or another thread's PR. Do not enable auto-merge, enqueue a merge, use a different identity, or direct-push PR changes to a target branch to evade review.
- Submit the PR URL, latest head commit, summary of changes, required evidence and check status to the repository owner or their Dot for independent review. Leave the PR open. Only the owner's Dot is authorized as an agent to review and merge qualifying submitted PRs; human owners retain their authority.
- The Dot must independently review the latest diff/head, applicable repository requirements and existing GitHub checks/protections; leave the PR open and identify the blocker if anything is missing or fails. This rule supersedes any previous individual-agent merge permission.


## Engineering and verification

Inspired by Lauren Tan's [pstack principles](https://github.com/cursor/plugins/tree/main/pstack); these rules work with any coding agent.

- Start with a clean feature branch. State the smallest observable outcome and reproduce bugs and trace their root cause before changing code.
- Prefer removing unnecessary complexity over adding frameworks. Model rules once and turn repeatable checks into executable tests instead of duplicating instructions.
- Run `python checks/verify.py` from the repo root before handoff. The check validates tracked HTML references (including filename case) and syntax-checks project JavaScript when present. It intentionally does not fetch external URLs or claim browser behavior passes.
- Open the actual `index.html` in a browser when behavior or visual changes are made; follow affected links or exercise changed controls, capture evidence, and add a regression test when practical.
- Deliver one focused PR: exact head, acceptance test, actual results, evidence, remaining gaps, and applicable principles plus their concrete decisions. Leave merge to the owner's Dot.
