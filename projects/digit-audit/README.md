# Digit Audit

An 8 × 8 image barely has room to move. How often does a classifier change its answer when the same handwritten digit shifts by just one pixel?

**The baseline missed 693 shifted views. The augmented model missed 14.** Both classified 358 of the 360 unmodified test images correctly.

## Results

| Test condition | Baseline SVM | Augmented SVM |
| --- | ---: | ---: |
| Original images | 99.44% | 99.44% |
| Shifted views, accuracy | 51.88% | 99.03% |
| Shifted views, macro F1 | 0.509 | 0.990 |
| Digits correct in all five positions | 35 / 360 | 352 / 360 |

The most common baseline mistake on shifted images was reading an 8 as a 1, which happened 38 times. The [confusion matrices](results.json) give counts by true digit (row) and prediction (column), ordered from 0 to 9.

| One-pixel shift | Baseline correct | Augmented correct |
| --- | ---: | ---: |
| Left | 187 / 360 | 357 / 360 |
| Right | 192 / 360 | 356 / 360 |
| Up | 190 / 360 | 354 / 360 |
| Down | 178 / 360 | 359 / 360 |

## Method

1. Load the 1,797 grayscale digits bundled with scikit-learn. Divide pixel intensities by the known maximum of 16.
2. Make a stratified split with seed 42 before generating any extra views. Reserve 360 images for evaluation and use 1,437 for training.
3. Fit a support vector classifier with an RBF kernel, C = 10 and gamma = 0.05. Fit a second classifier with identical settings on all 7,185 training views, including the originals and four translations each.
4. Test each model on the original images and the same four types of shift. Crop pixels at the far edge and fill the exposed edge with zeros. Count an image as correct in all positions only when all five predictions match its label.

## Reproduce the results

Use Python 3.12. From the root of this repository, run the following in a virtual environment.

```bash
cd projects/digit-audit
python -m pip install -r requirements.txt
python -m unittest -v
python audit.py
```

The [experiment](audit.py) prints a summary and writes [results.json](results.json). The [tests](test_audit.py) check border handling, split separation and agreement between the reported totals and the confusion matrices. No dataset download or API key is required after installation.

## Limits

The 1,440 shifted views come from the same 360 test images. They are correlated observations. Training uses the same types of translation as the stress test, so the result measures robustness to those specific changes. A random image split can include the same handwriting styles on both sides. Performance on unseen writers, photographs and larger shifts remains untested.

Data source — E. Alpaydin and C. Kaynak, [UCI Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), via scikit-learn’s `load_digits` subset. The split here is local to that subset.

Developed with AI coding assistance.
