# Is the result credible?

A wrong split invalidates every number after it. Check it before training, and again when a result looks too good. That is a bug until shown otherwise.

## Split

- **By what must generalize.** If one entity (a patient, a user, a document, a repository) yields several rows, all of them go to one split: `GroupShuffleSplit` or `StratifiedGroupKFold` on its id. For a forecast, train is strictly earlier, every feature is known at prediction time, and labels whose outcome window is still open stay out.
- **Use the official split** of a benchmark, or the number does not compare with the published ones.
- **Assert it in every fold.** The entity ids are disjoint and the last training time is before the first evaluation time. Print entities per split, not only rows. Keep a table of path, entity, label and split instead of moving files into folders.
- **Near-duplicates and augmented copies** stay on one side. For text, compare normalized matches first, then long shared n-grams or embeddings.

## Leaks after the split

- Imputers, scalers, encoders, vocabularies, feature selection and resampling are fitted on train alone, inside the pipeline that cross-validation refits.
- A feature that encodes the label, or is known only after the outcome.
- A decision threshold, early stopping or a choice of model that used test labels. Any set used to choose something is validation, and the report says so.
- Class weights or resampling, not both by default.

## Compare

- Write the metric, the baseline and the difference that would change the decision before fitting. Build the trivial baseline on the same split: `DummyClassifier`, the last value, or the untuned base model.
- For rare classes, accuracy hides the failure. Give precision and recall at the operating point.
- Match examples, prompts, decoding and scorer between models. A public benchmark may be in the pretraining data. When a model grades, check a sample by hand and report the agreement.
- Run one batch before a long run.
- Ask before the test set is used. It is used once.

## Report

The baseline beside the model, at least three seeds with mean and deviation or a note that it is one run, rows and entities per split, class balance, failures and the subgroups that got worse. Record the seed, library versions, commit and data version.

Keep data and results local unless sharing or paid work is authorized.

---
Adapted from other projects. See `../THIRD_PARTY.md`.
