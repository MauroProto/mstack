# Experiment rigor

For any work that trains a model and reports a number: classical ML, deep learning, fine-tuning a language model. It applies to every library. The guides of this pack are per library.

## Before training

1. **Fix the metric and the comparison first.** Write down the metric, the baseline, and what difference would change the decision, before any model is fitted. A metric chosen after seeing results is chosen to flatter them.
2. **Split by what must generalize.** If one entity (a patient, a user, a document, a repository) yields several rows, all its rows go to one split. If the data has an order in time, train is strictly earlier than validation and test, and every feature is known at the moment of prediction. Assert both: the splits share no entity, and the latest training timestamp is earlier than the earliest evaluation one, in every fold. Print the count of entities per split. The checklist is in `../guides/data-rigor-and-leakage/GUIDE.md`.
3. **Fit preprocessing on train only.** Scalers, imputers, encoders, vocabularies, feature selection, and resampling are fitted on the training split and applied to the others. Put them in the same pipeline as the model, so cross-validation refits them per fold.
4. **Build the trivial baseline.** The majority class or the mean (`DummyClassifier`, `DummyRegressor`), the last value for a forecast, the untuned base model for a fine-tune. Give it the same splits and seeds as the model.

## While developing

- **Tune on validation.** Hyperparameters, the decision threshold, early stopping, and the choice between models all use validation data or cross-validation on train.
- **The test split is used once, at the end.** Ask the user before you evaluate on it, and do not go back to tuning after you have seen the number. A test split that was used to choose anything is a validation split, and the report says that.
- **One step before a long run.** Run one batch or one step on a slice of the data first. It finds the shape error, the wrong column, and the NaN loss in seconds.
- **A result that is too good is a bug until shown otherwise.** Look for a leak before reporting it: a feature that encodes the label, duplicated rows across splits, a split by row where an entity repeats.

## A language model

- Check that the evaluation examples are not in the training data, and are not near-copies of it: compare normalized text for exact matches, then shared long n-grams or embedding similarity for near ones. Remove what you find from training, and report how many.
- A public benchmark may be in the pretraining data of the base model. Say so when the comparison depends on it.
- Evaluate the base model with the same prompts, the same decoding settings, and the same scorer as the fine-tuned one.
- When a model grades the outputs, check a sample of its grades by hand and report the agreement.

## Reporting

- Report the baseline next to the model, on the same split.
- When the cost allows, run at least three seeds and report the mean and the standard deviation. A difference smaller than the spread between seeds is not a result. When only one run is affordable, say it is one run.
- Give the sizes of the splits, in rows and in entities, and the class balance.
- Record what makes the run repeatable: the seed, the library versions, the commit, and the data version.

## Money and publishing

Ask before you start a paid job (a cloud GPU, a hosted training service), before you upload a model, a dataset, or metrics, and before you create anything public. Several guides of this pack describe tools whose defaults publish.

---
Written for mstack.
