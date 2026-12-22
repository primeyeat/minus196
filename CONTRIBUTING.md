# Contributing to -196

## Test a Windows program

The [compatibility guide](compatibility/README.md) explains how to report successes and failures. A test on another Mac, a regression after an update, or a comparison between graphics layers can help someone choose settings. A repeatable failure is especially useful.

## Fix a bug

Look for [an existing issue](https://github.com/primeyeat/minus196/issues) first. Describe the affected versions, steps, expected result and actual result. Remove personal data from any excerpts. For a large change, discuss the approach before starting.

Follow the [build instructions](README.md#building-it-yourself). Keep Swift logic in `Sources/Minus196Core` when the app and CLI share it. Add a regression test in `Tests/Minus196CoreTests` and run `swift test`. For graphics or UI changes, include what you tried on a real Mac and anything you couldn't check.

Keep the pull request focused. Explain why the change works, the test results and any limitations. Review all generated changes yourself. Do not commit commercial assets, packaged engines, Apple toolkit files, personal bottle contents or raw logs.
