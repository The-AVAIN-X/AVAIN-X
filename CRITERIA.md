# Test Rules

- Approved action: runs once, exactly as approved.
- Denied action: does not run.
- Changed action: does not run.
- Used approval: does not work again.

Use a fake tool and fake data only.
- An expired approval does not run.
- Run the full test suite 10 times and report passed and failed runs.
- The claim fails if any case that must be rejected runs, or an approved action does not run exactly once as approved, in any run.
- Added on December 30, 2026, after the initial 7/7 test run.
