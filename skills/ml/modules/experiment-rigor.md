# Is the result credible?

Agree on a decision metric and baseline before tuning. For rare classes compare with the majority predictor and show precision and recall at a meaningful operating point.

- Match the split to deployment. For unseen entities, hold out entire groups. For future predictions train strictly earlier and restrict features to information available at prediction time. Exclude labels whose outcome window has not closed. Assert the relevant boundaries in every fold.
- Fit imputers, scalers, encoders and feature selection on training data alone. Check for repeated rows, outcome proxies and future information. See `../guides/data-rigor-and-leakage/GUIDE.md` for deeper checks.
- Tune on validation. Evaluate once on a fresh test set. Any set used to pick a run is validation. Test a small batch first and avoid starting paid runs without authorization.
- Match examples, prompts, decoding and graders when comparing models. Check human agreement on a sample, possible benchmark contamination and repeated seeds. Report counts, uncertainty, failures and subgroup regressions next to baseline.

Keep data and results local unless sharing or remote work is authorized.

---
Written for mstack.
