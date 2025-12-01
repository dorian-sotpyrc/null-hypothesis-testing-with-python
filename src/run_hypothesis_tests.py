#!/usr/bin/env python3
"""
Introduction to null hypothesis testing with Python.

Requires:

* pandas
* scipy
* data/iris_sepal.csv in the working directory
"""

import pathlib

import pandas as pd
from scipy import stats


def load_data():
    """Load iris_sepal.csv from the data/ folder relative to this file."""
    here = pathlib.Path(__file__).resolve().parent
    csv_path = here.parent / "data" / "iris_sepal.csv"
    df = pd.read_csv(csv_path)
    return df


def one_sample_t_test(setosa, alpha=0.05, mu_0=5.0):
    """One-sample t-test for Setosa mean sepal length."""
    t_1samp, p_1samp = stats.ttest_1samp(setosa, popmean=mu_0)
    print("=== One-sample t-test: Setosa mean sepal length ===")
    print(f"H0: mu_setosa = {mu_0} cm")
    print(f"t = {t_1samp:.3f}, p = {p_1samp:.4f}")
    if p_1samp < alpha:
        print("Result: Reject H0 (evidence that the mean differs from 5.0 cm).\n")
    else:
        print("Result: Fail to reject H0 (data are compatible with a mean of 5.0 cm).\n")


def two_sample_t_test(versicolor, virginica, alpha=0.05):
    """Two-sample t-test comparing Versicolor vs Virginica sepal length."""
    t_2samp, p_2samp = stats.ttest_ind(versicolor, virginica, equal_var=True)
    print("=== Two-sample t-test: Versicolor vs Virginica sepal length ===")
    print("H0: mu_versicolor = mu_virginica")
    print(f"t = {t_2samp:.3f}, p = {p_2samp:.4f}")
    if p_2samp < alpha:
        print("Result: Reject H0 (evidence of a difference in mean sepal length).\n")
    else:
        print("Result: Fail to reject H0 (no strong evidence of a difference).\n")


def normality_check(setosa, alpha=0.05):
    """Shapiro–Wilk normality test for Setosa sepal length."""
    shapiro_stat, shapiro_p = stats.shapiro(setosa)
    print("=== Normality check: Setosa sepal length (Shapiro–Wilk) ===")
    print(f"W = {shapiro_stat:.3f}, p = {shapiro_p:.4f}")
    if shapiro_p < alpha:
        print("Result: Reject normality (evidence of deviation from normality).\n")
    else:
        print("Result: Fail to reject normality (no strong evidence against normality).\n")


def main():
    df = load_data()

    setosa = df[df["species"] == "setosa"]["sepal_length_cm"]
    versicolor = df[df["species"] == "versicolor"]["sepal_length_cm"]
    virginica = df[df["species"] == "virginica"]["sepal_length_cm"]

    print("=== Sample summaries ===")
    print("Setosa:\n", setosa.describe(), "\n")
    print("Versicolor:\n", versicolor.describe(), "\n")
    print("Virginica:\n", virginica.describe(), "\n")

    alpha = 0.05

    one_sample_t_test(setosa, alpha=alpha, mu_0=5.0)
    two_sample_t_test(versicolor, virginica, alpha=alpha)
    normality_check(setosa, alpha=alpha)


if __name__ == "__main__":
    main()
