# APA Informed Consent & 5-Stage Survey Flow

## 1. Informed Consent Entry (`consent-redesign.html`)
- **Ethics Badge & Title Card:** Displays study title (*Cognitive Justifications & Guarded Minds*), institutional affiliation, and an academic ethics badge.
- **Trust Matrix:** Three-pill summary highlighting:
  - **Duration:** 5–8 minutes
  - **Anonymity:** 100% de-identified (`ANON-XXXX` verification code)
  - **Protocol:** Academic Ethics (voluntary participation, right to withdraw)
- **Action Gate:** Mandatory *"I Consent & Begin"* button vs. clean exit.

## 2. Anti-Fatigue Survey Engine (`index.html`, `app.js`)
- **5-Stage Visual Stepper:** Tracks progress across 50+ items with a micro-progress bar, construct category badge, percentage completion, and estimated remaining time.
- **1-Question-Per-Screen Card:** Eliminates vertical scrolling fatigue; auto-advances **220 ms** after tapping a Likert option (1 = *Strongly Disagree* to 5 = *Strongly Agree*).
- **Data Integrity:**
  - `localStorage` auto-save on every tap for refresh/sleep recovery.
  - Completion duration tracking (total seconds elapsed) to flag speeding.
  - Embedded attention-check items.
- **Debriefing & Headless Ingestion:**
  - Displays study purpose, contact information, and 1-tap copy for `ANON-XXXX`.
  - Streams responses directly to Google Forms `/formResponse` into Google Sheets.
