# Debugging: full notes (for Claude builders)

## Order of work
1. Restate the symptom in one sentence with the exact command, input and output.
2. Reproduce with the smallest case; turn it into a failing test as soon as you can.
3. Bisect: by input (shrink it), by code path (add a probe at the midpoint), or by history (`git bisect run` on the failing test, when the suite is fast enough).
4. Compare a working and a failing case: what differs in input, environment, ordering or time?
5. Form one hypothesis that explains all observations, and predict what a probe will show. If the probe disagrees, discard the hypothesis rather than the probe.
6. Fix where the wrong value is created, not where it is noticed.
7. Write the regression test, run the focused tests, then the suite, remove probes.

## Patterns to check early
- Shared state between tests or runs; stale caches; order dependence.
- Time, timezone, locale, randomness, filesystem case sensitivity, relative paths and the current directory.
- Environment differences: `HOME`, `PATH`, Python version, missing optional tool.
- Off-by-one and empty-collection cases; `None` where a value was assumed.
- Concurrency: unsynchronized access, missing awaits, a lock held too long, timeouts too small for a slow local model.

## Anti-patterns
- Patching until it passes; sleeping to hide a race; swallowing exceptions; commenting out or loosening the failing assertion; changing several things at once; trusting an earlier explanation without re-checking.

## Fix rounds after a review
- Number the findings; for each: quote it, state the cause, the change, the test. Verify by re-running, then say what you verified. If a finding is wrong, show the evidence (code or output) in one line instead of ignoring it.
