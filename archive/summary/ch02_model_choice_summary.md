# Chapter 2: Time Series - Model Choice

## Summary

The model choice process in time series analysis seeks to balance goodness of fit against model complexity (bias). The fundamental question is whether adding an explanatory variable provides sufficient improvement in fit error reduction to justify the increased model complexity. This trade-off is formalized through the Akaike Information Criterion (AIC), which quantifies this decision framework mathematically.

The AIC formula consists of two components: a goodness-of-fit term based on forecast error variance and a bias penalty term that increases by 2 for each additional parameter. When adding a variable, if the reduction in forecast error variance exceeds 2, the AIC value decreases, indicating that the additional complexity is justified. Conversely, if the AIC value increases, the model should remain at its current specification. This quantitative threshold is rigorously grounded in information theory rather than being an arbitrary choice. The text notes that alternative criteria such as the Schwartz Information Criterion (SIC) and Bayesian Information Criterion (BIC) are also commonly used in practice.

## Key Concepts

- Trade-off between goodness of fit and bias
- Model parsimony principle (bang for the buck)
- Akaike Information Criterion (AIC) as a model selection tool
- Forecast error variance as a measure of fit quality
- Penalty term for model complexity (increases by 2 per parameter)
- Information-theoretic foundation for model selection criteria
- Alternative criteria: Schwartz Information Criterion (SIC) and Bayesian Information Criterion (BIC)

## Key Equations

- Akaike Information Criterion (AIC):

  AIC = n * log(sum(ei^2)/n) + 2k

  where:
  - ei = forecast error on the ith data point
  - n = number of data points
  - k = number of parameters in the model
  - First term represents goodness of fit
  - Second term represents bias penalty

- Decision rule: Select the model with the lowest AIC value
- Trade-off threshold: Adding a parameter is justified if error variance reduction exceeds 2
