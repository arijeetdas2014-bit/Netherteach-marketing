# Animation generators (not deployed)

These Python scripts write the device animations into `src/pages/*.html` and append their CSS to `assets/css/site.css`.

| Script | What it builds |
|---|---|
| `mbk.py` | The 3D MacBook + iPhone shell and the call-flow screen (`/call-flows-ivr` hero, homepage card 03) |
| `devpages.py` | `/business-phone` and `/business-sms` hero screens |
| `gs_devices.py` | Homepage "The Good Stuff" cards 01, 02 and the V2 AI Lead Agent (card 04) |

Important: each script cuts `site.css` from its own marker comment to the end of the file before re-appending.
If you re-run one, re-run every script listed after it, in this order: `mbk.py` → `devpages.py` → `gs_devices.py`,
and re-add any CSS that was appended by hand after those markers (mega menu, homepage stacking).
