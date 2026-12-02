---
name: factory-debugging
description: "A disciplined loop for bugs, failing tests, stalls, flaky behavior and review fix rounds: reproduce, locate the first wrong state, test one hypothesis, fix the cause, add a regression test. Use when a card is about a bug or failure, or in any fix round after a review."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.0.2"
  kind: spoke
  role: builder
  sources: superpowers
  trigger-keywords: (?<!\w)(?:fix(?:es|ed|ing)?|bugs?|regressions?|stall\w*|crash\w*|flak(?:y|iness)|root cause|failing|broken|hang\w*|errors?)(?!\w)
  trigger-files: (?!)
---

## Debugging loop
1. **Reproduce.** Get a failing test or exact command first. If you cannot reproduce it, say so and gather evidence (logs, versions, inputs); do not patch blind.
2. **Read the whole error.** Note the first failure, not the last; the first wrong value is usually upstream of the crash.
3. **Trace back.** Follow the bad value to where it first became wrong. Check recent changes with `git log -p` and `git diff` on that path.
4. **One hypothesis at a time.** State it, run the smallest experiment that could disprove it, change one thing, observe. Keep a short list of what you ruled out.
5. **Fix the cause, not the symptom.** No blanket `try/except`, retries, sleeps or skipped tests to hide it. Never weaken or delete a failing test to get green.
6. **Add the regression test** that fails without the fix and passes with it; keep it small.
7. **Verify.** Re-run the affected tests, then the suite once. Remove debug prints and temporary files.
- After two failed fixes, stop and re-read the code path and your assumptions. After three, list what you believed and check each against the code.
- Flaky or timing bugs: wait on a condition, not a fixed sleep; inject the clock.
- **Fix rounds:** take each review finding in order, state the fix and the test that covers it, and do not argue with a finding you can verify.
