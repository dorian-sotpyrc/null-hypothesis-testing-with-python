
# 🧪 Introduction to Null Hypothesis Testing with Python

### A Complete Beginner-Friendly Guide Using SciPy, Pandas and the Iris Dataset

Learn the foundations of **null hypothesis testing**, **t-tests**, **p-values**, and **normality checks** using clean, reproducible Python code.
This repository is the companion reference project for the PLEX tutorial:

👉 **Article:** *Introduction to Null Hypothesis Testing with Python*
[https://plexdata.online/post/introduction-null-hypothesis-testing-python](https://plexdata.online/post/introduction-null-hypothesis-testing-python)

This repo is designed to be **lightweight**, **educational**, and **practical** — perfect for students, analysts, data scientists, and engineers who want a simple but correct example of statistical hypothesis testing in Python.

---

## 📚 What You’ll Learn

This repository demonstrates:

### ✔️ How to frame statistical hypotheses

* Null hypothesis (**H₀**)
* Alternative hypothesis (**H₁**)
* Alpha level (**α**)
* Type I and Type II errors

### ✔️ How to perform common statistical tests in Python

Using **SciPy (`scipy.stats`)**:

* One-sample t-test
* Two-sample independent t-test
* Shapiro–Wilk normality test

### ✔️ How to work with real data

The compact `iris_sepal.csv` dataset contains:

* `species`
* `sepal_length_cm`

### ✔️ How to interpret results correctly

Including:

* What p-values do and do *not* mean
* When to reject or fail to reject the null
* Why normality matters (and when it doesn’t)

This project gives you a clean template you can re-use for your own experiments, A/B tests, or academic assignments.

---

## 📁 Repository Structure

```
.
├── README.md
├── requirements.txt              # Minimal dependencies (pandas, scipy)
├── data/
│   └── iris_sepal.csv           # Clean Iris subset used in examples
└── src/
    └── run_hypothesis_tests.py  # Complete executable script
```

Everything is intentionally simple and self-contained — no extra frameworks or unnecessary complexity.

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/dorian-sotpyrc/ull-hypothesis-testing-with-python.git
cd null-hypothesis-testing-with-python
```

### 2. Create a virtual environment (optional but recommended)

```bash
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the example script

```bash
python src/run_hypothesis_tests.py
```

You should see output similar to:

```
=== One-sample t-test: Setosa ===
t = 0.138, p = 0.8900
Fail to reject H0...

=== Two-sample t-test: Versicolor vs Virginica ===
t = -5.627, p < 0.001
Reject H0...

=== Shapiro-Wilk normality test ===
W = 0.955, p = 0.0540
Fail to reject normality...
```

---

## 🧠 Key Concepts Covered

### Null hypothesis (H₀)

A precise baseline claim (e.g., “The mean = 5 cm”) that we assume true unless the data strongly contradict it.

### Alternative hypothesis (H₁)

Your research hypothesis (e.g., “The mean ≠ 5 cm”).

### p-value

The probability of seeing data at least as extreme as yours *if the null hypothesis were true.*

### t-tests

Quantify how far your observed sample mean deviates from the null hypothesis.

### Normality testing

Ensures the mean-based assumptions used in t-tests are approximately valid.

---

## 🧬 About the Dataset: Iris Sepal Lengths

The original Iris dataset contains 150 measurement samples.
Here we use a clean subset:

* **Columns:** `species`, `sepal_length_cm`
* **Species:** Setosa, Versicolor, Virginica
* **Source:** UCI Machine Learning Repository

This compact format keeps the example simple and makes the code easier to follow.

---

## 📊 Code Summary (What the Script Does)

The main script:

```python
import pandas as pd
from scipy import stats

df = pd.read_csv("data/iris_sepal.csv")

setosa = df[df["species"] == "setosa"]["sepal_length_cm"]
versicolor = df[df["species"] == "versicolor"]["sepal_length_cm"]
virginica = df[df["species"] == "virginica"]["sepal_length_cm"]

# Hypothesis tests
stats.ttest_1samp(setosa, popmean=5.0)
stats.ttest_ind(versicolor, virginica, equal_var=True)
stats.shapiro(setosa)
```

Then prints readable interpretations.

---

## 🌱 Adapting This Project for Your Own Data

You can easily use this template for:

* A/B product tests
* Marketing experiments
* Medical or biological measurements
* Industrial quality control
* Academic coursework

Just replace:

* `iris_sepal.csv` with your own dataset
* The hypothesis values (e.g., `popmean=5.0`)
* The filters used for subgroups

---

## 📘 Full Article on PLEX

The complete accompanying tutorial lives here:

👉 [https://plexdata.online/post/introduction-null-hypothesis-testing-python](https://plexdata.online/post/introduction-null-hypothesis-testing-python)

Includes:

* Step-by-step reasoning
* Interactive tables
* SVG charts
* Explanations of mistakes to avoid
* Clear takeaway summaries

---

## 🏷️ Suggested GitHub Topics (paste into repo settings)

```
python
statistics
hypothesis-testing
scipy
pandas
data-science
tutorial
iris-dataset
t-test
machine-learning
education
```

These help SEO and improve discoverability.

---

## 📄 License

MIT License
(You may replace with your own.)

---

## 🤝 Contributing

PRs, issues, and suggestions are welcome.
If you extend this with ANOVA tests, Mann–Whitney U, bootstrapping, or confidence intervals, feel free to contribute!

---

## ⭐ If this helped you…

Please star ⭐ the repository — it helps others discover it and supports ongoing educational projects like this.


