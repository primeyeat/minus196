# What runs on your Mac?

[Search the reports](reports.csv) by program, chip or graphics layer. On GitHub, use the filter above the table. Each row describes one setup. A game that launches on an M5 might fail on an M1.

The first four entries come from the [original MacBook Air tests](https://github.com/primeyeat/minus196/blob/cd5d87c8fa5960efa35d2b7a5f289236d50de5fa/README.md#what-has-been-tried). Unknown means that detail wasn't recorded. No rows here change how the app launches programs.

## Share a result

[Send a report](https://github.com/primeyeat/minus196/issues/new?template=compatibility.yml) or [edit the CSV on GitHub](https://github.com/primeyeat/minus196/edit/main/compatibility/reports.csv). Pick one. You can report a failure, a regression or an improvement. You don't need to install another graphics layer or buy a game.

1. Choose a program you already use. Record its version, the Mac model and chip, macOS version, -196 version and the graphics layer selected in the bottle.
2. Repeat a concrete action. For games, try going beyond the menu, loading a save and checking audio or a controller. For stores, distinguish opening the installer from signing in or launching a game.
3. Say how far you got and what failed. If you compared settings, mention the one you changed and the difference you saw. Include resolution and preset for frame rates.

| Result | What you observed |
| --- | --- |
| Runs | You used the main feature or played the game. Mention how long. |
| Partial | Some features worked. Name the first blocker or defect. |
| Fails | You couldn't install or start the program. Say where it stopped. |

## Add a row

Append one line to [reports.csv](reports.csv). Keep the header and existing reports. Use the same spelling for the program as earlier rows. Quote any field containing a comma, and double any quotation marks inside it. Use one physical line per result.

```csv
program,version,mac,macOS,minus196,graphics,result,observation
```

Use a numeric macOS version and -196 release number. For graphics, choose `DXMT`, `D3DMetal`, `DXVK`, `Wine`, `Auto` or `Unknown`. Use `Unknown` for a program version you can't find. Keep one row per setup and result. If you repeated a test with identical settings, expand its observation or discuss it in an issue.

Share only what you personally tested. Leave out personal paths, account names, logs, serial numbers, scripts, installers and launch arguments. Run `python3 compatibility/check.py` from the repository root or let the pull request check do it for you.
