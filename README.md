<div align="center">
  <img src="hero_banner.svg" alt="Psychology Study Platform Banner" width="100%" />
</div>

# Psychology Study Platform

> Mobile-first, anti-fatigue psychological research survey engine with APA informed consent and zero-cost headless Google Forms ingestion.

<div align="center">
  <a href="explainer_demo.mp4">
    <img src="explainer_preview.gif" alt="Architecture Explainer Preview" width="85%" />
  </a>
  <br/>
  <sub>Click the preview to watch the full 4:3 Ligne-Claire architecture explainer (<code>explainer_demo.mp4</code>).</sub>
</div>

---

## Architecture Overview

<div align="center">
  <img src="architecture_diagram.svg" alt="Headless Survey Architecture" width="100%" />
</div>

- **APA Informed Consent (`consent_flow_spec.md`):** Trust matrix (5–8 min duration, 100% de-identified `ANON-XXXX` receipt, academic ethics protocol) with mandatory consent gate.
- **Anti-Fatigue Survey UI (`index.html`, `styles.css`):** 1-question-per-screen card layout with **220 ms** auto-advance on tap, 5-stage visual stepper, and `localStorage` auto-save.
- **Headless Ingestion (`firebase.json`):** Static CDN delivery with 302 root redirect and direct `/formResponse` streaming to Google Sheets.

## Stress-Test Protocol & Metrics

<div align="center">
  <img src="latency_metrics.svg" alt="Gradual Escalation Stress-Test Tiers" width="100%" />
</div>

Run the sanitized gradual escalation stress test (`stress_test_protocol.py`, summarized in `benchmark_summary.json`):

```bash
python stress_test_protocol.py 20 5 "Tier 1"
python stress_test_protocol.py 100 20 "Tier 2"
python stress_test_protocol.py 200 40 "Tier 3"
```

## License

MIT License — see [LICENSE](LICENSE).
