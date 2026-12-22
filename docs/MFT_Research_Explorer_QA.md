# Interactive research explorer — verification

Source snapshot: 66299e363b53968532fc2f76ee1d408a79773f76. HTML: [MFT_Research_Explorer.html](MFT_Research_Explorer.html).

- 106 pure JavaScript numerical assertions passed in the available V8 runtime using the same functions embedded in the HTML.
- 55 UI/structural assertions passed against a minimal DOM test double: presets, chart path generation, distance ranking reversal, ledger authorization/reset, 30 case records, navigation anchors.
- Case data and recorded results were retrieved from the frozen source snapshot. No external runtime resources are required. No empirical model fitting or normative changes were made.
- Actual graphical browser rendering and browser/device accessibility testing were not performed. The demo is a simplified educational ledger, not the full research state machine. See the MFT-004 audit for the full validator.

To use: download the HTML file from GitHub and open it in a browser. The repo file view does not execute scripts; no GitHub Pages setting was changed.
