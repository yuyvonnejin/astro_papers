# Chapter 2: Time Series - Modeling Stock Prices

## Summary

The most commonly assumed model for stock price movement is the log-normal process, wherein the logarithm of the stock price follows a random walk. This framework posits that stock prices exhibit martingale properties, meaning the expected price at the next time period approximately equals the current price, subject to random fluctuations. The martingale assumption is empirically reasonable and forms the foundation of modern financial modeling.

When a random walk is differenced, the resulting increments constitute a white noise series, as each increment represents an independent drawing from a normal distribution. Applied to the log-normal stock price model, this differencing operation yields stock returns, implying that returns themselves follow a white noise process. Empirical analysis of General Electric stock over 100 days supports this assumption: the autocorrelation plot of returns shows negligible correlation values, and the Q-Q plot demonstrates approximate normality, validating the white noise characterization.

The predictive implications of the random walk model are severely limiting for profitable trading. Since a random walk is a martingale, the expected value of the next increment is zero, providing no actionable forecasting advantage. Multi-step ahead predictions fare no better, as the expected increment remains zero while the variance increases, expanding the range of possible outcomes and magnifying prediction error. Unlike stationary processes, which exhibit mean reversion and enable bounded predictions, random walks offer no reliable basis for predicting returns from historical data alone.

However, the chapter concludes with a crucial insight for pairs trading: while individual stock prices are non-stationary random walks unsuitable for prediction, it may be possible to construct portfolios whose combined time series exhibit stationarity. Such stationary portfolios would possess mean-reverting properties, rendering their returns predictable and creating opportunities for systematic profit generation. This observation provides the theoretical foundation for statistical arbitrage strategies explored in subsequent chapters.

## Key Concepts

- Log-normal process: the logarithm of stock price follows a random walk
- Martingale property: expected future price equals current price
- Differencing: transformation that converts random walk to white noise
- Stock returns as white noise: returns exhibit zero autocorrelation and normality
- Non-stationarity of stock prices: prices are not mean-reverting
- Unpredictability of random walk increments: zero expected value with increasing variance
- Portfolio stationarity: constructing stationary portfolios from non-stationary individual stocks
- Mean reversion in stationary processes: predictable behavior enabling trading strategies

## Key Equations

- Return approximation: log(p2) - log(p1) = (p2 - p1) / p1
- Random walk increment: expected value E[Δp] = 0
- White noise property: differenced random walk yields i.i.d. normal increments
