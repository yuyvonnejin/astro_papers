# Chapter 2: Time Series - Autocorrelation

## Summary

The autocorrelation function is a fundamental analytical tool for examining temporal dependencies within stochastic time series data. It quantifies the strength of the linear relationship between a time series value at the current time and its values at various points in the past. The core question addressed is whether current observations are correlated with past observations separated by specific time intervals, or lags.

The autocorrelation function is visualized through a correlogram, which plots the correlation coefficient against the time lag. The x-axis represents the lag length (the temporal distance between observations), while the y-axis represents the correlation coefficient for that specific lag. This correlation is estimated using the formula that compares values separated by a given lag against the mean of the time series, with the numerator capturing the covariance between lagged values and the denominator normalizing by the variance.

The autocorrelation function serves as a characteristic signature or fingerprint for time series, enabling analysts to identify patterns and distinguish between different types of time series behavior. This diagnostic tool plays a critical role in time series characterization and model selection in quantitative finance applications, particularly in identifying mean-reverting properties essential for pairs trading strategies.

## Key Concepts

- Autocorrelation: The correlation between a time series and a lagged version of itself
- Time lag (tau): The temporal distance between current and past observations
- Correlogram: The empirical plot of estimated autocorrelation values against time lags, serving as a proxy for the theoretical autocorrelation function
- Autocorrelation function as a time series signature: A distinctive pattern that characterizes the temporal dependence structure of a stochastic process
- Linear relationship measurement: Quantifying the strength of association between temporally separated observations

## Key Equations

- Autocorrelation coefficient estimator: rho-hat(tau) = [sum from t=1 to T-tau of (y_t - y-bar)(y_(t+tau) - y-bar)] / [sum from t=1 to T of (y_t - y-bar)^2]

Where:
  - rho-hat(tau) is the estimated autocorrelation at lag tau
  - y_t is the time series value at time t
  - y-bar is the sample mean of the time series
  - T is the total number of observations
  - tau is the time lag
