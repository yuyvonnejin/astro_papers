# Chapter 2: Time Series

**Part 1: Background Material**

*Pages 27-49*

---

14
OVERVIEW
A time series is a sequence of values measured over time. These values may
be derived from a fixed deterministic formula, in which case they are re-
ferred to as a deterministic time series. Alternately, the value may be ob-
tained by drawing a sample from a probability distribution, in which case
they may be termed as probabilistic or stochastic time series. In this chapter,
we will focus on stochastic time series.
Now, if the value at each instance in a stochastic time series is drawn
from a probability distribution, how is it different from repeated drawings
from a probability distribution? The added twist is that the probability dis-
tributions used for the drawings can themselves vary with time. The formal
specification prescribing ways in which the distributions could vary with
time and the discipline of analyzing stochastic time series was pioneered
and popularized by Nobert Weiner.1 For this reason, the subject area is also
referred to at times as Weiner filtering.
In the early days of Weiner filtering, the ideas were in theorem form,
and to use them in practical applications one had to work through the rig-
orous mathematical definitions and theorems. Along came George Box and
Gwilym Jenkins in the early 1970s, who formulated the application of
Weiner filtering concepts into a recipe-like format. Their step-by-step pre-
scription to the process of model building not only had great intuitive appeal
but also managed to transform what was considered an esoteric science into
a robust engineering discipline. The approach could now be readily applied
to forecasting problems. The methodology gained instant popularity with
time series analysts and has become the staple by far for the analysis of sto-
CHAPTER2
Time Series
1Nobert Weiner is also credited with coining the word cybernetics, the shortened
version of which is the ubiquitous cyber, which has by usage become a prefix for a
lot of terms associated with the Internet.

chastic time series. Fittingly, their methodology for time series forecasting is
referred to as the Box-Jenkins approach. In this chapter, we will describe the
Box-Jenkins approach. Instead of doing this by definition, we will attempt
to do this by way of construction and examples.
We begin by introducing some basic notation. Throughout the chapter
the value of a time series at time t is denoted as yt. It then follows that the gen-
eral time series is the set of values yt, t = 0, 1, 2, 3...T. We denote this as yt.
AUTOCORRELATION
Let us begin the discussion by introducing the notion of the autocorrelation.
Given a stochastic time series, the first question one tends to ask in the
process of analysis is, “Is there a relationship between the value now and the
value observed one time step in the past?” We can choose to answer the
question by measuring the correlation between the time series values one
time interval apart. The strength of the (linear) relationship is reflected in the
correlation number. And what about the relationship of the current value to
the value two time steps in the past? What about three time steps in the past?
The question seems to repeat itself naturally for the whole range of time
steps. The answer to these questions, spanning the entire range of time steps,
could very well be the autocorrelation function.
The autocorrelation function is the plot of the correlation between val-
ues in the time series based on the time interval between them. The x-axis de-
notes the length of the time lag between the current value and the value in
the past. The y-axis value for a time lag t, (x = t) is the correlation between
the values in the time series t time units apart. This correlation is estimated
using the formula
(2.1)
where y– is the calculated average of variable y.
The plot of the estimated correlation against time intervals forms an es-
timation of the autocorrelation function, called the correlogram. It serves as
a proxy for the autocorrelation function of the time series.
We shall see in the ensuing discussions that the autocorrelation function
serves as a signature or fingerprint for a time series and plays a key role in
characterizing various cases of the time series that we describe in the fol-
lowing sections.
ˆ( )
[
][
]
(
)
ρ τ
τ
τ
=
−
−
−
−
= +
=
∑
∑
1
1
1
2
1
T
t
t
t
T
T
t
t
T
y
y y
y
y
y
Time Series
15

TIME SERIES MODELS
The approach we will adopt in the description of time series models is to start
with the special cases and eventually build up to the generalized version.
White Noise
The white noise is the simplest case of a probabilistic time series. It is con-
structed by drawing a value from a normal distribution at each time in-
stance. Furthermore, the parameters of the normal distribution are fixed and
do not change with time. Thus, in this case, the time series is equivalent to
drawing samples repeatedly from a probability distribution. If we denote the
value from the drawing at time t as et, the value of the time series at time t
is then yt = et.
Note that there is no special requirement in the definition of white noise
that the invariant distribution be a normal or Gaussian distribution. This is,
however, the most widely used version of white noise in practice and is re-
ferred to as Gaussian white noise.
A plot of a white noise series is shown in Figure 2.1a. The correlogram
for that time series is calculated as is shown in Figure 2.1b. Note that at the
lag value of zero, the correlation is unity; that is, every sample is perfectly
correlated with itself. At all the other lag values the measured correlation is
negligible. Let us see why that is. At all time steps, the values are drawn from
identical independent normal distributions. It is also a fact that the correla-
tion between independent random variables is zero; that is, they are uncor-
related. Therefore, for a white noise series, the correlation between the
values for all time intervals is zero, and this is reflected in the correlogram.
But what is the genesis of the term white noise? It has to do with the Fourier
transform of the autocorrelation function. A discussion of that is a little be-
yond the scope of this introduction, so for that we direct the reader to other
books written in the area, as noted in the reference section.
Let us now focus on the predictability of the white noise time series. The
question we ask is as follows: Does knowledge of the past realization help in
the prediction of the time series value in the next time instant? It does help
to some extent. Knowledge of the past realization helps us to estimate the
variance of the normal distribution. This enables us to arrive at some intel-
ligent conclusions about the odds of the next realization of the time series
being greater than or less than some value.
Summing up, in a white noise series, the variance of the value at each
point in the series is the variance of the normal distribution used for draw-
ing the white noise values. This distribution with a specific mean and vari-
ance is time invariant. Thus, a white noise series is a sequence of uncorrelated
random variables with constant mean and variance.
16
BACKGROUND MATERIAL

2Beta in this connotation is a nondescript Greek symbol denoting a constant and has
no relationship to the CAPM model.
Moving Average Process (MA)
We now generate another time series from the white noise series above. The
value yt of this time series at time t is given by the rule
yt = et + bet–1
(2.2)
In words, the time series value is the sum of the current white noise realiza-
tion plus beta2 times the white noise realization one time step ago. Note that
Time Series
17
FIGURE 2.1B
White Noise ACF.
FIGURE 2.1A
White Noise Series.
10
30
50
70
90
–2
–1
0
1
2
3
0
5
10
15
20
Lag
–0.2
–0.0
0.2
0.4
0.6
0.8
1.0
Auto Correlation

when b = 0, this is the same as the white noise series. In Figure 2.2a is a plot
of a time series of this type. This specific time series was generated from the
white noise sequence in Figure 2.1 using the formula yt = et + 0.8et–1. The cor-
relogram of the series is plotted in Figure 2.2b. In the correlogram, note that
there is a steep drop in the value after t = 1. To see why that is, let us con-
sider the time series values for the three consecutive time steps t, t + 1, and
t + 2.
yt = et + bet–1
(2.3)
yt+1 = et+1 + bet
yt+2 = et+2 + bet+1
18
BACKGROUND MATERIAL
FIGURE 2.2A
MA(1) Series.
10
30
50
70
90
–3
–2
–1
0
1
2
3
FIGURE 2.2B
MA(1) Series ACF.
0
5
10
15
20
Lag
–0.2
–0.0
0.2
0.4
0.6
0.8
1.0
Auto Correlation

Observe that the values one time interval apart (t = 1) have in their terms
one common white noise realization value (albeit with different coefficients).
Between yt and yt+1 the common white noise realization is et. Similarly, be-
tween yt+1 and yt+2 there is et+1. Because of this, we expect there to be some
correlation between them.
However, between yt and yt+2, values two time intervals apart (t = 2), we
have no common white noise realizations. They are independent drawings
from normal distributions and are therefore uncorrelated (correlation = 0).
Thus, after exhibiting strong correlation after one time step, the correlation
goes to zero from the next time step onward. This would explain the steep
drop in correlation after t = 1.
To examine the predictability of this time series, we again ask the same
question: Does knowledge of the past realization help in the prediction of
the next time series value? The answer here is a resounding yes. At time step
t we know what the white noise realization was at time step t – 1. Thus our
prediction for time step t would be a value that is normally distributed with
the mean,
. The variance of the predicted value would be the
variance of the et, which is same as the variance of the white noise used to
construct the time series. Since these values are based on the condition that
we know the past realization of the time series, they are called the condi-
tional mean and the conditional variance of the time series. To conclude,
knowledge of the past definitely helps in the prediction of time series.
Summing up, the preceding series was constructed using a linear com-
bination (moving average) of white noise realizations. The series is therefore
called a moving average (MA) series. Also, because we used the current
value and one lagged value of the white noise series, the series qualifies as a
first-order moving average process, denoted as MA(1). This idea is easily
generalized to a series where the value is constructed using q lagged values
of white noise realizations.
yt = et + b1et–1 + b2et–2 +...+bqet–q
(2.4)
Such a series is called the moving average series of order q or an MA(q)
series.
Autoregressive Process (AR)
In the previous example we had constructed a time series by taking a linear
combination of a finite number of past white noise realizations. In this sec-
tion we will construct the series using a linear combination of infinite past
values of the white noise realization. In practice, though, infinity is approx-
imated by taking a very large number of values. A question that immediately
pops to mind is that if we add an infinite sequence of numbers, will the
sum not go to infinity? In some instances it might go to infinity. There are,
yt
t
pred =
−
βε
1
Time Series
19

however, cases where the sum of an infinite sequence of numbers is actually
a finite value.3 Let us denote the value of the time series at instant t as
yt = et + aet–1 + a2et–2 +...
(2.5)
The infinite moving average representation above is called the MA(•) rep-
resentation. To simplify Equation 2.5, consider the value of the time series
at t – 1. It is given as
yt–1 = et–1 + aet–2 + a2et–3 +...
(2.6)
Examining the two equations, note that we can write yt in terms of yt–1 as
follows:
yt = ayt–1 + et
(2.7)
In words, the value at time t is alpha times the value at time t – 1 plus a white
noise term. Note that alpha may be viewed as the slope of the regression be-
tween two consecutive values of the time series. Since the next value in the
time series is obtained by multiplying the past value with the slope of the
regression, it is called an autoregressive (AR) series. Figure 2.3a is the plot of
the AR time series, generated using the white noise values seen in Figure 2.1.
The corresponding correlogram is shown in Figure 2.3b. Notice that the
correlation values fall off gradually with increasing lag values; that is, there
is not much of a sharp drop. To get an insight into why that is, let us apply
the same kind of reasoning as we did for the MA model. Every time step has
in it additive terms comprising all the previous white noise realizations.
Therefore, there will always be white noise realizations that are common be-
tween two values of the time series however far apart they may be. Natu-
rally, we can expect there to be some correlation between any two values in
the time series regardless of the time interval between them. It is therefore
not surprising that the correlation exhibits a slow decay.
To answer the predictability question, here, too, as in the moving aver-
age case, knowledge of the past values of the time series is helpful in pre-
dicting what the next value is likely to be. In this case we have
.
The conditional variance of the predicted value would be the variance of the
et, which is same as the variance of the white noise used to construct the time
series.
The one-step autoregressive series may be extended to an autoregressive
(AR) series of order p, denoted as AR(p). The value at time t is given as
y
y
t
t
pred =
−
α
1
20
BACKGROUND MATERIAL
3We touch upon this topic very briefly in the appendix. However, for a full-blown
discussion on stability analysis, we recommend that the reader follow up with the
references.

yt = et + a1yt–1 + a2yt–2 +...+ apyt–p
(2.8)
It is, however, important to bear in mind that the generalized AR series
is generated from a white noise series using linear combinations of past
realizations.
The General ARMA Process
The AR(p) and MA(q) models can be mixed to form an ARMA(p, q) model.
By extrapolation it is easy to see that the generation rule for an ARMA (p, q)
process is given as
Time Series
21
FIGURE 2.3A
AR(1) Series.
10
30
50
70
90
–4
–2
0
2
4
FIGURE 2.3B
AR(1) Series ACF.
0
5
10
15
20
Lag
–0.2
–0.0
0.2
0.4
0.6
0.8
1.0
Auto Correlation

(2.9)
We once again underscore the main point (hoping to drive it home) by quot-
ing our constant refrain pertaining to Weiner filtering: The preceding mod-
els are all constructed using a linear combination of past values of the white
noise series. An important consequence of that fact is that the sum of two in-
dependent ARMA series is also ARMA.
The Random Walk Process
An important and special ARMA series that merits discussion is the random
walk. The random walk has been studied extensively by scientists from var-
ious disciplines. Phenomena ranging from the movement of molecules to
fluctuations of stock prices have been modeled as random walks. Let us
therefore discuss this in some detail.
A random walk is an AR(1) series with a = 1. From the definition of an
AR series given, the value of the time series at time t is therefore
yt = et + et–1 + et–2 +... = et + yt–1
(2.10)
In words, the random walk is essentially a simple sum of all the white noise
realizations up to the current time. The AR representation provides an al-
ternate way to look at the random walk. It is the value of the time series one
time step ago plus the white noise realization at the current time step. The
white noise realization at the current time step in the case of the random
walk is known as the innovation. Figure 2.4 is a picture of the random walk
generated using the white noise series in Figure 2.1.
Let us now begin to examine some properties of the random walk. What
do we expect the variance of the random walk to be at time t? Applying the
formulas from the appendix in Chapter 1 on the MA(∞) (infinity) represen-
tation of the random walk, along with the fact that white noise drawings are
uncorrelated, we have
(2.11)
Since these random white noise drawings all have the same variance, the
variance of the random walk at any time t is clearly
(2.12)
Note that in this case the variance depends on the time instant, and it in-
creases linearly with time t. (If the variance increases linearly with t, then the
var
var
y
t
t
t
( ) =
( )
ε
var
var
var
var
var
yt
t
t
t
( ) =
( ) +
(
) +
(
) +
+
( )
−
−
ε
ε
ε
ε
1
2
1
L
t
t
t
q
t
q
+
+
+
+ … +
[
]
−
−
−
ε
β ε
β ε
β ε
1
1
2
2
y
y
y
y
t
t
t
p
t
p
=
+
+ … +
[
] +
−
−
−
α
α
α
1
1
2
2
22
BACKGROUND MATERIAL

standard deviation increases linearly with
). In this case, unlike all the
previous cases, the variance increases monotonically with time; that is, the
values are capable of moving to extremes with the passage of time. Also, the
statistical parameters like the unconditional mean and variance are not time
invariant, or stationary. The series is therefore called a nonstationary time
series.
The correlation between a value and its immediate lagging value is 1.
Our prediction for the next time step would then be a value with mean
equal to the current time step; that is,
. The variance, of course,
is the variance of the white noise realizations. As a matter of fact, our pre-
diction for any number of time steps would be a distribution whose mean is
the current value of the series. However, because the variance increases lin-
early with time, the error in our prediction progressively increases with the
number of time steps.
Of the different time series reviewed so far, the random walk is the only
series in which the prediction of the mean value for the next time step is the
current value. Such series where the expected value at the next time step is
the value at the current time step are known as martingales. The random
walk qualifies as a martingale.
The random walk also exhibits a strong trending behavior. Let us ex-
amine that statement by contrasting the behavior of the random walk with
y
y
t
t
pred =
−1
t
Time Series
23
FIGURE 2.4
Random Walk Series.
10
30
50
70
90
–5
0
5
10
15

other time series. The other time series tend to oscillate about the mean of
the series; that is, they exhibit mean reversion. To see what we mean, we
suggest that the reader examine the time series plots and see how many
times the different time series cross the mean (zero in this case). It is easy
to see that the random walk has the least number of zero crossings. Even
though the increments to the series at each time instance have equal odds of
being positive or negative, it is not uncommon for the random walk series to
stay positive (or negative) during the entire time.
FORECASTING
Having discussed the stochastic time series models, let us now direct our at-
tention to the problem of forecasting. The classical forecasting problem may
be stated as follows: We are given historical time series data with values up
to the current time. We are required to predict the value of the next time step
value as closely as possible. In the stochastic time series context, this means
that we first identify the ARMA model that is most likely to have resulted in
the data set and then use the estimated parameters of the model to forecast
the next value of the time series.
Let us now formally lay down the steps involved in forecasting prob-
lems involving stochastic time series. The solution method is best described
as a three-step process. The first step involves transforming the time series
such that it is amenable to analysis. We call this the preprocessing step. The
data are then analyzed for patterns that may clue us in on the dynamics of
the time series. This means that we identify the ARMA model that is likely
to have resulted in the data. This is the analysis step. Finally, we make our
prediction in the prediction step. We now discuss each of the three steps in
detail.
Preprocessing involves dealing with pesky issues like checking for miss-
ing values, weeding out bad data, eliminating outliers, and so forth. It may
also involve transforming the time series to prepare it for analysis. A simple
transformation may be to subtract the mean of the series. Other methods
may involve creating a new time series by a functional transformation. The
application of the logarithmic function to values of the given series prior to
analysis is a good example. In the context of ARMA models, an important
transformation technique that is frequently used is known as differencing. It
is a process by which a new series is constructed by taking the difference be-
tween two consecutive values in the given series. Let us discuss the motiva-
tion for doing that. The ARMA model based forecasting is typically focused
on the stationary time series. If we are given a series that is deemed nonsta-
tionary, differencing helps transform the nonstationary series into a station-
ary series. The output from the differencing operation may be viewed as the
24
BACKGROUND MATERIAL

4Eviews, S-Plus, and SAS are some software packages that deal with time series mod-
eling and forecasting.
series of increments to the current value. Thus, analyzing the differenced
output amounts to studying the changes in the values as opposed to the val-
ues themselves.
The next step is the analysis step. It involves identifying the ARMA
model used to generate the given time series data. An ARMA model is com-
pletely identified when we are given the white noise series and the rule to
generate the time series from the white noise realizations. Sometimes, the
white noise series is implicit. The estimated ARMA parameters are, how-
ever, stated explicitly. But why should we try to fit an ARMA model to a
given data set? The answer is simply that ARMA models provide an empir-
ical explanation for the data without concerning themselves with theoretical
justifications. This makes them readily applicable to a variety of situations.
Also, the fact that ARMA models are empirical is not necessarily a bad
thing, as insights from the model fitting exercise can be later used to con-
struct a plausible theory.
Once the underlying ARMA model is identified, we can proceed to the
prediction step. We use the model parameters to predict the next value in the
series. This completes the forecasting exercise. As seen earlier in our discus-
sion of the ARMA model, the prediction of the next time step value is rather
straightforward once the model is identified. Therefore, insofar as forecast-
ing is concerned, identifying the correct model is key to obtaining a good
forecast. Not surprisingly, a good portion of the field of time series analysis
is focused on model identification.
GOODNESS OF FIT VERSUS BIAS
We noted that identifying the right model is key to obtaining a good fore-
cast. There are quite a few software packages4 that estimate parameter val-
ues for ARMA models. While they are based on a variety of approaches, the
basic underlying theme in all of them remains the same; that is, the goal to
find the most appropriate ARMA model. Note the use of the term most ap-
propriate. Let us focus on what it actually means.
Intuitively, a model may be deemed appropriate based on the accuracy
with which it is able to account for the given data set. Let us call the num-
ber that quantifies this accuracy the “goodness of fit” measure. An example
of the goodness of fit measure is the least squares criterion, which is simply
the sum of squares of the prediction error. Prediction error is defined as
the difference between the actual observation and the value predicted by the
model. The idea then is to find a model that minimizes the least squares
Time Series
25

criterion (sum of squared errors) for the given data. Another example of the
goodness of fit measure is the maximum likelihood criterion. This is a num-
ber representative of the probability that the given data set was produced
by a particular set of parameter values. The idea here is to find the parame-
ters that maximize the probability, or the maximum likelihood criterion.
Thus, the goodness of fit measure helps identify the best model for the given
data set.
Of course, the preceding statement is not without caveats. Let us say
that we are required to choose the best four-parameter model fitting the
data. The goodness of fit criterion would do a wonderful job in helping us
achieve that. It is, however, very likely that the best five-parameter model
would have a better goodness of fit score. As a matter of fact, we can in all
likelihood keep improving our goodness of fit score by increasing the num-
ber of explanatory variables. Therefore, using the goodness of fit score with-
out reservation amounts to advocating the philosophy of the more the
merrier for explanatory variables.
Is that necessarily a good thing? What happens when we apply the
model to out-of-sample data? Will we get the same level of accuracy? To see
the logic more clearly, let us discuss an extreme case where we fit 100 data
points with a 100th-order polynomial (100 explanatory variables). With
that, we can get an exact fit to the data and the best possible goodness of fit
score ever. However, as a working model for prediction, it is probably not
much use to us. Increasing the parameters indefinitely may result in a model
that fits the current data set but performs poorly when used outside the cur-
rent sample. Restating, we could say that our model with a large number of
explanatory variables is hopelessly biased to the current data set. So, here is
our dilemma: We can improve the goodness of fit by increasing the number
of explanatory variables and run the risk of bias, or we can use few ex-
planatory variables and possibly miss further reduction in forecast error.
The question at this point is, “How do I know the point at which I have a
reasonable goodness of fit, and at the same time know that I am not overly
biased to the current data set?” The resolution of this forms the topic of dis-
cussion in the following section.
MODEL CHOICE
The model choice process attempts to achieve a trade-off between goodness
of fit and bias. In order to decide whether to increase the number of ex-
planatory variables, we pose the question, “Am I getting sufficient bang for
the buck in terms of fit error reduction for the addition of the new explana-
tory variable?” If I am, then let us go with the additional variable; otherwise,
we stick with the model at hand.
26
BACKGROUND MATERIAL

The Akaike information criterion (AIC) quantifies the preceding trade-
off argument.5 In general, every model with k parameters is associated with
an AIC number as follows:
(2.13)
where ei is the forecast error on the ith data point. Here, the first term rep-
resents the goodness of fit, and the second term is the bias. For every addi-
tional variable, the second term increases by a value of 2. However, when a
variable is added, we expect the fit to improve and the variance of the fore-
cast error to go down. If this reduction is more than 2, then the AIC value
for the model with an additional variable will be lower, and we will have got
our proverbial bang for the buck. If the value is higher, then the trade-off is
not worth it, and we stick with the current model.
The rationale for the AIC formula and the quantitative value used for
trade-off has a strong foundation in information theory and is far from
arbitrary. Further follow-up material on this can be found in the reference
section.
Example
The application of the AIC idea is illustrated in the following exercise. An
AR(3) time series that was generated is shown in Figure 2.5a. AR models of
various orders were fit to it and the AIC values calculated. The result is plot-
ted in Figure 2.5b. The x-axis denotes the number of parameters in the AR
AIC =



+
=∑
n
e
n
k
i
i
n
log
2
1
2
Time Series
27
FIGURE 2.5A
AR(3) Series.
0
20
40
60
80
–4
–2
0
2
4
100
5AIC is but one of many cost functions. The Schwartz information criterion (SIC)
and the Bayesian information criterion (BIC) are also popular.

RAINING ON THE PARADE
If you ever happen to make a presentation involving data analysis,
here is a situation that you might encounter. After all the preparation
involving umpteen coffees, and bleary-eyed but vigorous mouse click-
ing at statistical packages as you present your forecasting model, there
is a wise guy in the audience who quips, “I am sure I can fit any model
to the degree of accuracy I want by adding a lot of variables. I do not
see how your model is any good.” While you would like to stare him
down until he sulks and quietly leaves the room, more often than not
the wise guy happens to be the boss. Unfortunately for you, more often
than not he is also correct.
The key, however, is to be one up on the wise guy! Based on the
preceding discussion you can now wax eloquently about the tug of war
between goodness of fit and the evil of bias and how you have metic-
ulously taken into account the effect of adding multiple variables in the
forecasting model. Dazzle everyone with your slides on AIC calcula-
tions and top it off with an out-of-sample test.
If your presentation is close to end of fiscal year, you can chuckle
to yourself about the bump in bonus you are likely to see due to this.
28
BACKGROUND MATERIAL

model and the y-axis is the AIC value. Note that the AIC value registers a
minimum at four parameters. This is three AR parameters and a constant
value for the mean of the series. Using more parameters will result in a bet-
ter goodness of fit but will not help in forecasting. In some instances, it might
actually hurt the forecasting results.
Time Series
29
FIGURE 2.5B
AIC Plot.
0
AIC Value
80.00
2
4
6
Number of Parameters
8
10
70.00
60.00
50.00
40.00
30.00
20.00
10.00
0.00

MODELING STOCK PRICES
The model that is most commonly assumed for stock price movement is
called a log-normal process; that is, the logarithm of the stock price is as-
sumed to exhibit a random walk. Let us discuss the implications of such an
assumption.
First, this says that the logarithm of the stock price is a martingale. This
is to say that the observed price of a stock at the next time period is roughly
equal to the price at the current time, give or take a few. That is definitely
reasonable.
Next, let us examine the resulting time series when we difference the
random walk. Differencing the random walk yields the increment to the ran-
dom walk at each time step. The set of increments by definition are drawings
from a normal distribution. But this is exactly how white noise is defined.
Thus, differencing a random walk results in a white noise series. Also, bear
in mind that the differencing output of the log-normal process (the difference
in the logarithm of the prices) can be interpreted as the stock return.6 Putting
the two together, the implication of the log-normal assumption is that stock
returns are essentially a white noise process. Let us look at the plausibility of
this implication. Figure 2.6a is a plot of the logarithm of the price of GE
(General Electric) over a 100-day period. The series is then differenced,
yielding the differenced plot in Figure 2.6b. To quickly check the nature of
differenced values (returns), we urge the reader to examine Figure 2.6d. It is
a Q-Q plot of the returns versus the normal distribution. The closer the
points are to the straight line, the more the actual distribution behaves like
a normal distribution. The autocorrelation plot of the returns is depicted in
Figure 2.6c. Note that the correlation values are negligible, signifying that an
assumption of white noise for the differenced series in a random walk is def-
initely plausible.
Now, let us discuss the issues surrounding predictability in a random
walk. We know that for a random walk the predicted value at the next time
step is the value at the current time step. That is all fine, but the purpose of
prediction is to make profits, and profits are made by correctly predicting
the increment to the random walk in the next time period. However, because
the random walk is a martingale, the mean value of the predicted increment
is zero. The actual realized value of the increment is anybody’s guess. Does
the situation improve when we try to predict values two time steps ahead?
Not very much really. The mean value of the predicted increment is still
30
BACKGROUND MATERIAL
6
. Hence the difference in the logarithm may be construed
to be the return.
log(
)
log(
)
p
p
p
p
p
2
1
2
1
1
−
≈
−

Time Series
31
FIGURE 2.6A
GE Series.
10
30
50
70
90
3.05
3.10
3.15
3.20
3.25
3.30
FIGURE 2.6B
Returns.
0
Returns
0.08
2
4
6
8
10
0.06
0.04
0.02
0.00
–0.02
–0.04
–0.06
FIGURE 2.6C
GE Returns Q-Q Plot.
Lag
–0.8
1.3
–2.9
0.00
0.05
–0.05
Auto Correlation
FIGURE 2.6D
GE Returns ACF.
0
5
10
15
20
Lag
–0.2
–0.0
0.2
0.4
0.6
0.8
1.0
Auto Correlation

zero. If anything, the variance of the normal distribution two time steps
away increases, and the plausible range of values that the increment can as-
sume actually increases, further increasing our prediction error. Therefore,
knowing the past history of a random walk is not much help in predicting
the forward-looking increments.
The situation is very different for stationary processes. Armed with the
knowledge that stationary processes are mean reverting, one can predict the
increment to be greater than or equal to the difference between the current
value and the mean. The prediction is guaranteed to hold true at some point
in the future realizations of the time series.
However, stock prices are modeled as a log-normal process, and that is
definitely not stationary. So, where does that leave us in terms of making
profits? Definitely not anywhere close to making money. The reader is prob-
ably wondering what the point of this whole chapter is. If the logarithm of
stock prices is assumed to be random walk, there is no need to go at it in a
roundabout way. Just say it is futile trying to predict stock returns and leave
it at that. But all hope is not lost. We shall see in the later chapters that it
may be possible to construct portfolios whose time series are actually sta-
tionary, and the returns for those portfolios are indeed predictable. Let us
stop here with this teaser.
SUMMARY
A time series is constructed by periodically drawing samples from prob-
ability distributions that vary with time.
The white noise process is the most elementary form of time series and
is generated by drawing samples from a fixed distribution at every time
instance.
ARMA time series are generated using fixed linear combinations of
white noise realizations.
Time series forecasting for ARMA processes involves deciphering the
linear combination and the white noise sequence used to generate the
given data and using it to predict the future values.
A random walk process is the time series where the current value is a
simple sum of all the white noise realizations up to the present time.
A random walk is a nonstationary time series.
Nonstationary time series are usually transformed to stationary time se-
ries using differencing.
The logarithm of the stock price series is usually modeled as a random
walk.
32
BACKGROUND MATERIAL

FURTHER READING MATERIAL
Time Series
Diebold, Francis X. Elements of Forecasting. (Cincinnati, Ohio: South Western Col-
lege Publishing, 1998).
AIC
Akaike, H. “A New Look at Statistical Model Identification.” IEEE Transactions on
Automatic Control 19 (1974): 716–723.
Time Series
33

APPENDIX
Lag 1 Correlation in a MA(1) Series
The variance of yt can be calculated using the preceding formulas as
Therefore, unlike the white noise series, this series has a nontrivial correla-
tion structure.
Lag 1 Correlation in a AR(1) Series
The variance at each time instant is given as
If a > 1, the series explodes and the variance becomes infinity. However,
when a > 1, the variance can be calculated as the sum of an infinite geo-
metric series and written as
The covariance is given as
cov
,
var
y
y
E y y
E
y
y
y
t
t
t
t
t
t
t
t
−
−
−
−
(
) = [
] =
+
(
)
[
] =
( )
1
1
1
1
α
ε
α
var
var
yt
t
( ) =
( )
−
ε
α
1
2
var
var
y
E y
t
t
t
( ) = ( ) =
+
+
+
+ …
(
)
( )
2
2
4
6
1
α
α
α
ε
y
t
t
var
var
=
( )
( )
=
+
2
1
β
ε
β
β
corr y
y
E y y
y
y
E
y
y
t
t
t
t
t
t
t
t
t
,
var
var
var
var
−
−
−
−
−
(
) =
[
]
( )
(
)
=
(
)
( )
(
)
=
1
1
1
1
2
1
β
ε
var
t
=
+
(
)
( )
β
ε
2
1
var
var
var
var
cov
,
yt
t
t
t
t
t
t
( ) =
+
(
) =
( ) +
(
) +
(
) =
−
−
−
ε
βε
ε
β
ε
β
ε
ε
1
2
1
1
2
34
BACKGROUND MATERIAL

The correlation is therefore
Conditions under Which the Maximum Likelihood
Is Equivalent to Minimizing Sum of Squares
The substitution of the logarithm of the likelihood criterion with the sum of
the squared errors hinges on a key assumption. The assumption is that the
errors follow a normal distribution with a zero mean. Based on this as-
sumption, every error value may be assigned a probability of occurrence.
We now make another assumption that the errors are independent of each
other. Then the probability (likelihood) of obtaining the following error se-
quence is the product of these probabilities.
Now, taking the logarithm of the above equation on both sides we have an
expression for logarithm of the likelihood.
Let us examine our motivation for doing that. If we arrange a sequence of
numbers in ascending or descending order and take their logarithms in se-
quence, the logarithms are guaranteed to be in ascending or descending
order, as the case may be. We might say that transforming a set of numbers
into their logarithms preserves their ranks. Therefore, maximizing the log-
likelihood is equivalent to maximizing the likelihood. We shall see in the fol-
lowing discussion that the log-likelihood can be simpler to deal with.
log
log
( )
log
likelihood
(
) =
[
] = −
(
) −
=
=
∑
∑
p e
N
e
i
i
N
i
i
N
1
2
2
1
2
2
1
2
π
σ
p
p ei
i
N
error
(
) =
( )
=∏
1
p e
e
i
i
( ) =
−(
)






1
2
2
2
π
σ
exp
/
corr y
y
y
y
y
y
y
t
t
t
t
t
t
t
,
cov
,
var
var
var
−
−
(
) =
(
)
( )
=
( )
( )
=
1
1
α
α
Time Series
35

Examining the expression for logarithm of the likelihood, we see that
the only variable term is
. Note that this is the sum of squared errors
multiplied by the negative sign. Thus, maximizing the logarithm of the like-
lihood is the same as minimizing the sum of squared errors. Therefore, in sit-
uations where we make the assumptions as discussed, then the sum of
squares multiplied by a negative sign may be used as a proxy for the max-
imum likelihood.
−
=∑ei
i
N
2
1
36
BACKGROUND MATERIAL
