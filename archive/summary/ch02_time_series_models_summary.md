# Chapter 2: Time Series - Time Series Models

## Summary

This section builds time series models from simple to complex, beginning with white noise as the foundation. White noise is a sequence of uncorrelated random variables drawn from a fixed normal distribution at each time step, exhibiting zero autocorrelation at all non-zero lags and constant mean and variance. The correlogram confirms this independence structure, showing unity correlation at lag zero and negligible correlation thereafter.

The Moving Average (MA) process constructs a time series by taking linear combinations of current and lagged white noise realizations. An MA(1) process follows the form yt = et + bet-1, where the current value depends on the present white noise term plus a weighted past term. This introduces temporal dependence: consecutive values share common white noise realizations and thus exhibit correlation, but values separated by more than q lags in an MA(q) process are uncorrelated, producing a sharp drop in the autocorrelation function after lag q. Knowledge of past realizations enables prediction through conditional mean and variance estimation.

The Autoregressive (AR) process expresses the current value as a linear combination of past series values plus white noise. An AR(1) process takes the form yt = ayt-1 + et, which can be equivalently represented as an infinite moving average MA(infinity) of white noise terms. Unlike MA processes, AR correlograms exhibit gradual decay because any two values in the series share multiple common white noise components regardless of temporal separation. The general AR(p) form uses p lagged values of the series itself weighted by coefficients.

The ARMA(p,q) model combines both autoregressive and moving average components, mixing p lagged series values with q lagged white noise terms. A critical special case is the random walk, an AR(1) process with coefficient alpha = 1, where yt = yt-1 + et. The random walk is nonstationary with variance increasing linearly over time (var(yt) = t * var(et)), exhibits strong trending behavior with minimal mean crossings, and qualifies as a martingale since the expected next value equals the current value. Unlike stationary processes that exhibit mean reversion, the random walk can drift to extreme values over time, making prediction error grow unboundedly with forecast horizon.

## Key Concepts

- White noise: Sequence of uncorrelated random variables with constant mean and variance
- Gaussian white noise: White noise drawn from normal distributions
- Autocorrelation function (ACF) / Correlogram: Plot of correlation versus lag
- Moving Average (MA) process: Linear combination of current and lagged white noise terms
- MA(q): Moving average of order q using q lagged white noise realizations
- Autoregressive (AR) process: Current value as weighted sum of past series values plus noise
- AR(p): Autoregressive process of order p using p lagged series values
- MA(infinity) representation: Expressing AR as infinite sum of white noise terms
- ARMA(p,q): Combined autoregressive and moving average model
- Random walk: AR(1) with coefficient = 1; sum of all past white noise realizations
- Innovation: White noise term added at current time step in random walk
- Stationarity: Time-invariant statistical parameters (mean, variance)
- Nonstationarity: Time-varying statistical parameters
- Martingale: Process where expected next value equals current value
- Mean reversion: Tendency to oscillate around series mean
- Trending behavior: Sustained directional movement without mean reversion
- Conditional mean/variance: Expected value and variance given past realizations

## Key Equations

- **White Noise**: yt = et, where et ~ N(mu, sigma^2)

- **MA(1)**: yt = et + beta * et-1

- **MA(q)**: yt = et + beta1 * et-1 + beta2 * et-2 + ... + betaq * et-q

- **AR(1) - MA(infinity) form**: yt = et + a * et-1 + a^2 * et-2 + ...

- **AR(1) - Recursive form**: yt = alpha * yt-1 + et

- **AR(p)**: yt = et + alpha1 * yt-1 + alpha2 * yt-2 + ... + alphap * yt-p

- **ARMA(p,q)**: yt = [alpha1 * yt-1 + alpha2 * yt-2 + ... + alphap * yt-p] + [et + beta1 * et-1 + beta2 * et-2 + ... + betaq * et-q]

- **Random Walk**: yt = yt-1 + et = et + et-1 + et-2 + ... (sum of all innovations)

- **Random Walk Variance**: var(yt) = t * var(et) (linearly increasing with time)

- **MA(1) Conditional Mean Prediction**: yt_pred = beta * et-1

- **AR(1) Conditional Mean Prediction**: yt_pred = alpha * yt-1

- **Random Walk Prediction**: yt_pred = yt-1 (martingale property)
