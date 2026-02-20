# Chapter 2: Time Series - Overview

## Summary

This chapter introduces the foundational concepts of time series analysis with emphasis on stochastic time series, which form the basis for pairs trading analysis. A time series is defined as a sequence of values measured over time, distinguished between deterministic time series (derived from fixed formulas) and stochastic time series (obtained by drawing samples from probability distributions). The key characteristic of stochastic time series is that the probability distributions used for successive drawings can themselves vary with time.

The chapter positions itself within the historical development of the field, noting that stochastic time series analysis was pioneered by Norbert Weiner, whose work led to the field of Weiner filtering. While early approaches were highly theoretical and mathematically rigorous, George Box and Gwilym Jenkins revolutionized the field in the early 1970s by transforming Weiner filtering concepts into a practical, recipe-like methodology. Their step-by-step prescription for model building made time series analysis accessible as a robust engineering discipline, particularly for forecasting problems.

The chapter adopts the Box-Jenkins approach as its primary framework and presents it through construction and examples rather than formal definitions. This pedagogical choice reflects the practical orientation of the text toward quantitative trading applications. The chapter establishes basic notation conventions, representing the value of a time series at time t as yt and the general time series as the set of values yt, t = 0, 1, 2, 3...T.

## Key Concepts

- Deterministic time series: sequences derived from fixed formulas
- Stochastic time series: sequences obtained by drawing samples from probability distributions that can vary with time
- Weiner filtering: the formal discipline of analyzing stochastic time series, pioneered by Norbert Weiner
- Box-Jenkins approach: a practical, step-by-step methodology for time series model building and forecasting developed in the early 1970s
- Time series notation: yt represents the value at time t; yt represents the complete series from t = 0 to T
- Transformation from theoretical framework to engineering discipline: the evolution from rigorous mathematical theorems to applicable forecasting methods
