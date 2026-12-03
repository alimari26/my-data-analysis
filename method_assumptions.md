# Assumptions and checks for the analyses

## What we know about this file

- It has 569 records, 357 benign and 212 malignant, and no empty cells.
- It has 30 numeric measurement columns plus a numeric-looking ID and categorical diagnosis.
- Several measurement columns are strongly correlated; for example, `radius_mean` and `perimeter_mean` have a Pearson correlation of about 0.998.
- Some measurements have long upper tails or extreme values. The `radius_mean` values, for example, extend to 28.11, and `area_se` has a standard deviation larger than its median.
- Unique IDs do not establish that records are independent or that each record represents a different person.

## Descriptive statistics and charts

These are summaries and pictures, not tests that require normally distributed data. They still rely on the values and column labels being read correctly and the measurements having consistent meanings. Histograms depend on the chosen bin widths. Means and standard deviations can be pulled by extreme values; medians and quartiles are less sensitive. The bar-chart error bars we made show plus/minus one standard deviation, not confidence intervals.

**Check:** confirm the headerless column order and units with a data dictionary; inspect suspicious extremes and the zeroes in concavity and concave-point measurements; remember the ID is not a measurement.

## Pearson correlation

Pearson correlation describes a **linear** relationship between two numeric columns. It does not require the columns to be normally distributed just to calculate the coefficient. Normality (more precisely, a suitable joint distribution) matters for conventional significance tests and confidence intervals, which we did not calculate. Outliers can strongly change the coefficient, and a curved relationship can be missed. Independent observations are important for inferential claims.

**Possible risks here:** radius, perimeter, and area are strongly correlated and may partly reflect the same underlying size pattern. A high correlation does not show that one measurement causes another.

**Check:** plot each pair and look for curves, outliers, and subgroups; confirm that repeated or related records are not being treated as independent.

## Welch two-sample t-test

The test compared `radius_mean` for benign and malignant records. It assumes independent observations and tests a difference in group **means**. It does not assume equal group variances. The exact small-sample test relies on within-group distributions being approximately normal; with these group sizes (357 and 212), the test is often fairly robust, but extreme skew or influential outliers can still matter. The test also assumes the groups and measurement were chosen appropriately; repeatedly testing many columns without adjustment increases the chance of false positives.

**Possible risks here:** the radius distribution has a high-value tail, and independence cannot be verified from the CSV alone. The p-value is not an effect-size measure and does not establish cause or clinical importance.

**Check:** inspect group-specific distributions and outliers; verify one independent record per unit being studied; report the mean difference and a confidence interval as well as the p-value. If exploring many measurements, account for multiple comparisons.

## Logistic regression and train/test evaluation

The model predicted the two-category `diagnosis` using all 30 measurement columns. Logistic regression does **not** require predictors to be normally distributed. It does assume that numeric predictors have an approximately linear relationship with the **log-odds** of the outcome unless nonlinear terms are added. It also relies on independent observations and can have unstable or hard-to-interpret coefficients when predictors are highly correlated or when some feature patterns nearly separate the classes. The model used standardization in a pipeline, fitted on training data only.

The 80/20 split was stratified and used a fixed random seed, but a single split can give a result that varies by which records land in the test set. Evaluation also assumes the held-out records represent the population where the model will be used. The test rows came from this same file, not an external source. Accuracy and error rate depend on the classification threshold and the relative cost of false positives versus false negatives.

**Possible risks here:** many of the 30 predictors are strongly correlated, the dataset is modest in size, and external representativeness is unknown. A high score on this split does not prove the model will generalize or be appropriate for clinical decisions.

**Check:** verify independence and label quality; inspect calibration and class-specific errors; repeat evaluation with stratified cross-validation and, ideally, an external test set; choose the threshold based on the consequences of errors. Do not interpret predictive performance as evidence of causation.

## K-means clustering

K-means does not require normally distributed columns. It does rely on Euclidean distances being meaningful after scaling and tends to work best for compact, roughly spherical clusters with comparable spread. It is sensitive to outliers, feature selection, scaling, and the chosen number of clusters. Cluster labels are arbitrary and it always assigns every record to a cluster, even if the record is between groups.

The data were standardized, and `id` and `diagnosis` were excluded from fitting. Two clusters had the highest silhouette score among the tested choices from 2 through 6 (about 0.345); this is a comparison within that range, not proof that two natural groups exist. Correlated measurements can effectively give the same underlying pattern extra weight even after standardization.

**Check:** examine cluster stability across random seeds and feature choices; inspect the silhouette score and cluster profiles; consider whether highly correlated features should be reduced or grouped. Diagnosis can help describe clusters afterward, but it was not used to form them.

## General checks before trusting results

1. Confirm what each row represents, whether records are independent, and what the measurement units and zeroes mean.
2. Check for duplicate or related records, data-entry errors, outliers, and shifts in measurement procedures.
3. Use plots to examine distributions and relationships rather than relying only on summary numbers.
4. Separate exploratory findings from confirmatory tests, and account for repeated testing where relevant.
5. Validate predictive models on new, representative data and judge errors in light of their real-world consequences.
