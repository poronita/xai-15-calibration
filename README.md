# Can the probabilities be believed?

**Question:** Does a forest saying 80 percent mean 80 percent, and does calibration help?

## Result

![result](figure.png)

| model | ece | brier | log_loss |
|---|---|---|---|
| forest | 0.0829 | 0.067 | 0.2554 |
| forest + isotonic | 0.0148 | 0.0583 | 0.2184 |

Isotonic calibration cut expected calibration error from 0.083 to 0.015.

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

A small test set makes reliability bins noisy.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
