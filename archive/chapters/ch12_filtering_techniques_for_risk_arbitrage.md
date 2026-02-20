# Chapter 12: Filtering Techniques for Risk Arbitrage

**Part 3: Risk Arbitrage Pairs**

*Pages 202-223*

---

189
INTRODUCTION
In Chapter 11 we discussed that the risk neutral probabilities of merger can
be evaluated from the value of the spread as observed in the marketplace.
The reasoning was that market forces that affect the value of the spread take
into account the risk of deal completion. It is probably true that in most
cases the deal completion risk is the predominant factor affecting the spread
dynamics. However, the spread is also subject to idiosyncratic movement on
the part of any one of the two stocks in question. This movement can be due
to a variety of reasons that have nothing to do with the deal completion risk
and hence contributes to what we shall term noise in the evaluation of the
spread-implied probabilities. This fact is rather evident from the raw plot of
the spreads.
Some of the reasons for this behavior could be due to the bid-ask spread
of the individual stocks and the order of the buys and sells as they occur on
each individual stock. It could also be due to the market maker, looking to
adjust inventory. The market maker may move the price sufficiently higher
or lower albeit on a temporary basis to produce the desired supply or de-
mand in the stock and thereby adjust his inventory levels. Another reason
for the spread movement could be attributed to short covering on the target
stock especially right after the merger announcement. Therefore, when at-
tempting to evaluate the deal break probabilities, we need to bear in mind
that the observed spread is not a consequence of the deal risk alone.
However, if the deal risk is the predominant driver of the spread dy-
namics, the other effects may be treated as noise and filtered using classical
filtering methods. In this chapter, we propose the Kalman filter for the task.
The primary reason for proposing the Kalman filter is that it is robust and
easy to use. Unlike Weiner filtering methods, which are valid only for sta-
tionary stochastic signals, the Kalman filter may be applied to a wide vari-
ety of situations without restriction. This property conveniently precludes us
from coming to any conclusions on the stationarity of the spread and makes
it a suitable candidate method.
CHAPTER12
Spread Inversion

A comprehensive introduction to the Kalman filter is provided in Chap-
ter 4. However, for sake of continuity we will summarize the method here
in a few sentences. The idea of Kalman filtering revolves around the notion
of state of the system. The process involves a sequence of state predictions
followed by observations. The predictions are then reconciled with the ob-
servations to obtain the best estimate of the state. Applying the idea to our
situation, let the state correspond to the logarithm of the spread. This
process then translates as follows. First, we make a prediction of the next
value for the log-spread and follow this with an observation after the elapsed
time. The predicted log-spread and the observed log-spread are then recon-
ciled to form the best estimate of the spread at that time instance. The
process is then repeated for the next time step.
Based on the discussion here, it is now obvious that Kalman filter de-
sign for our problem involves two main steps. First, we need to design the
prediction method that we plan to use, to provide us with an a priori
estimate of the state. Next, we need to model the observation process. The
outcome from the observation modeling process is a means of observing
the state along with a method to estimate the error variance in the obser-
vation. Once we have the prediction and observation, the Kalman filtering
process provides us with the means to reconcile between them to come up
with an estimate of the state; that is, the logarithm of the spread. This
value can in turn be used to estimate the spread implied probability of deal
break. Let us now discuss the modeling process for the prediction and ob-
servation equations.
THE PREDICTION EQUATION
The prediction equation is essentially an equation specifying the state tran-
sition for the Kalman filter. Since in our case the state corresponds to the
logarithm of the spread, the state equation in our case involves coming up
with a prediction scheme for the value of the spread at the next time step.
We of course have at our disposal all the past values of the spread right up
to the current time step. Let us therefore discuss how we can achieve that.
In order to motivate our choice for the state equation, we recall the dif-
ference equation from the previous chapter.
(12.1)
The left-hand side of the equation is equivalent to the rate of information
flow. The right-hand side is the return in excess of the risk-free rate. The
log
log
log
log
π
π
failure
t
failure
t
2
1
(
) −
(
) = −
−
(
) +
(
) −
(
)
r t
t
S
S
t
t
2
1
2
1
190
RISK ARBITRAGE PAIRS

implication is that under static interest rate conditions and a constant rate
of information arrival at the market, the rate of decay of the spread would
be a constant. However, the various milestones leading to the merger like
the filing of documents, the proxy vote, and so forth, all happen at discrete
times. So, how realistic is the assumption of a constant rate of information
flow? It turns out that it is not terribly unrealistic. When the merger an-
nouncement is made and events are set into motion, it creates an expecta-
tion in the marketplace as to the timing of the various milestones leading to
the merger. If a day passes without any news contrary to expectation, then
it strengthens the expectations. In that sense, the mere passage of time may
be construed as providing information leading to the strengthening of ex-
pectations—one of the very rare cases in the market where no news is con-
sidered good news.
A constant rate of information flow, according to the model, carries
with it the implication that the logarithm of the spread approaches zero in a
linear fashion. In fact, this would be a very reasonable assumption, if the
deal were to proceed without any hiccups. However, given the vicissitudes
of the deal process, such an assumption might prove to be untenable. Nev-
ertheless, it may still be reasonable to assume that the logarithm of the
spread is piecewise linear; that is, the rate of spread reduction is about the
same as observed in the recent past. Therefore, we model the spread at the
next time instant to be the current spread decremented by the instantaneous
rate of reduction of the spread. The state equation is given as
Xt = Xt–1 + ∆t–1 + et
(12.2)
where ∆t–1 is the instantaneous rate of change of the spread. Note that Equa-
tion 12.2 can also be viewed as the first two terms of a Taylor expansion of
the spread about Xt–1.
This, therefore, brings us to the requirement of specifying a scheme to
evaluate the instantaneous rate of change of the spread, ∆t–1. A naive method
would be to use the correction rate of the past time step given by
(12.3)
A little more sophisticated method would be to take the minimum variance
weighted average of the past two correction rates given by
(12.4)
where rt is the weight. Alternately, one could obtain an estimate of the cor-
rection rate by taking the mean correction rate over the past d time steps;
that is,
∆t
t
t
t
t
t
t
t
t
t
t
r X
X
r
X
X
−
−
−
−
−
−
−
−
−
=
−
(
) +
−
(
)
−
(
)
1
1
1
2
2
2
2
3
3
1
ˆ
ˆ
ˆ
ˆ
|
|
|
|
∆t
t
t
t
t
X
X
−
−
−
−
−
=
−
1
1
1
2
2
ˆ
ˆ
|
|
Spread Inversion
191

(12.5)
Thus, the process of evaluating the instantaneous rate of reduction of the
spread could vary depending on d, the number of time steps in the past that
we use in our estimation. Consequently, we could have different state equa-
tions corresponding to different values of d, the lag parameter, and for each
such state equation, a version of the Kalman filter could be implemented.
But which one of the state equations is most suited for our purpose? Let
us defer this question for now and address it a little later in the chapter.
Another point that is noteworthy in the modeling of the prediction
equation is the fact that the actual equation used is different for each time
step. The exact values for the coefficients in the prediction equation are es-
timated at each time step based on the instantaneous rate of spread reduc-
tion. This is a little different from typical Kalman filter implementations that
have a fixed prediction equation with fixed coefficients. We are now ready
to move on to the observation equation.
THE OBSERVATION EQUATION
The observation at a given time instant is the logarithm of the spread. Asso-
ciated with an observation is a measure of the error. The magnitude of this
error is quantified in terms of the error variance. The observation equation
is written as
Yt = Xt + ht
(12.6)
where Yt is the logarithm of the observed spread at time t and ht is the ob-
servation error with zero mean and variance
. We now therefore need to
estimate the variance of our observation.
To estimate the variance of the observation, we draw on the notion of
realized volatility. Realized volatility is essentially an empirical volatility
measure that sums the squared tick-by-tick returns over a given period. The
construction of the realized volatility measure is based on some theoretical
results of integrated volatility defined in the context of continuous stochas-
tic processes. A detailed discussion on realized volatility measures and its
scaling properties can be found in the reference material.
Bear in mind that if we use the realized volatility as a measure of the
variance in the observation, then we would need access to tick data. The
σηt
2
∆
∆
t
t
t
t
t
t
d t
d
t
d t
d
t
t
t
t
d t
d
X
X
X
X
d
X
X
d
−
−
−
−
−
−
−
−−
−−
−
−
−
−−
−−
=
−
(
)+ … +
−
(
)
=
−
(
)
1
1
1
2
2
1
1
1
1
1
1
1
ˆ
ˆ
,
,
ˆ
ˆ
ˆ
ˆ
|
|
|
|
|
|
192
RISK ARBITRAGE PAIRS

spread can then be evaluated on a tick-by-tick basis and the sum of squared
returns on the spread could be used as a measure of observation variance. In
the absence of tick data we use the following approximation to estimate the
realized volatility measure. Initially, the four spreads corresponding to the
open high low and close prices for the day of the two stocks are computed.
Note that the times in which the two stocks registered their highs could be
different; nevertheless, we treat them as if the highs were registered simulta-
neously. The sum of squared returns on the spread is calculated on the two
possible spread paths; namely, open-high-low-close and open-low-high-
close. The smaller of the two values is then chosen to be the variance of the
observation. The question the reader might ask at this point is, “Is this re-
ally the variance of the error in the observation?” It is probably not. How-
ever, the variances thus calculated are not used to price any instrument. It
should suffice that the measured variances are proportional to the actual
error variances and that the relative order of the errors associated with the
observations is preserved. This ensures that the weighting of the observa-
tions in the evaluation of the state estimate in done in a consistent manner
resulting in state estimates that seem to be satisfactory.
To get an intuitive feel for the volatility measure, consider the following.
As the spread gets closer to zero, the bid-ask spread of the individual stocks
measured as a percentage of the spread between the two stocks becomes
higher. It then gets increasingly harder to tell whether the change in spread
is real or due to microstructure or bid-ask effects. Thus, as the spread re-
duces, we should expect an increase in its variance.
APPLYING THE KALMAN FILTER
Summarizing the discussions so far, in order to apply the Kalman filtering
approach to smooth the spread, we went through the exercise of modeling
the prediction equation and the observation equation. The Kalman state in
our situation corresponds to the logarithm of the true spread, and the ob-
servation corresponds to the logarithm spread as observed in the market.
The state equation as applicable in our situation is given as
Xt = Xt–1 + ∆t–1 + et
(12.7)
where Xt is the state at time t, ∆t–1 is the time derivative of Xt–1, and et is the
state noise. The time derivative ∆t–1 may be estimated by measuring the av-
erage change in the spread over different lag values. The observation equa-
tion is given by
Yt = Xt + ht
(12.8)
Spread Inversion
193

where Yt is the observation and ht is the observation noise with zero mean
and variance of
.
With this information we are now ready to apply the Kalman-filtering
ideas in a recipe-like fashion (as discussed in Chapter 4). We list the recipe
below once again for sake of continuity. The a priori estimate of the state at
time t given all observations up to time t – 1 is denoted as
, and the
posteriori estimate of the state at time t given all the observations up to time
t is given as
. The various steps are then as follows:
1. Evaluate
and
using the state equation.
2. Find the observation Yt and
by observing the system.
3. Evaluate Kt, also known as the Kalman gain, which will be used to ob-
tain the linear minimum error variance estimate.
4. Evaluate
given by
5. Finally, evaluate
These steps are repeated for the next time step. The exact formulas to use for
the various steps are derived in simplified form in the appendix.
MODEL SELECTION
Note that based on the preceding scheme, we have multiple models for the
prediction equation. The differentiating factor amongst them is d, the lag
factor used in the estimation of the instantaneous error correction rates. For
each of the prediction equations, we can implement a unique Kalman filter-
implementation. We therefore need to choose the implementation that
is most appropriate; that is, we need to make an appropriate choice for the
parameter d.
The principle guiding our choice for the lag value d is the maintenance
of the delicate balance between prediction and observation. Relying overly
on the prediction would mean that we rely excessively on our model and do
not give enough weight to what is observed in practice. However, relying too
much on the observation would mean that we do not have any view what-
soever on where the spread must be and so must rely excessively on the noisy
observation. The right model choice achieves a happy medium between the
two extremes. Let us therefore look at how we can quantify this notion of a
happy medium.
The basic idea is to work with the two sources of error; namely, the
measurement/observation error and the state transition prediction error.
We denote the measurement cost as the sum of all measurement errors
and the prediction cost as the sum of all the prediction errors. More pre-
cisely, if X1,X2,X3, . . . ,Xn are the estimated states of the Kalman filter,
var ˆ
|
Xt t
(
)
ˆ
ˆ
|
|
X
K Y
X
t t
t
t
t t
−
−
+
−
(
)
1
1
ˆ
|
Xt t
var Yt
( )
var ˆ
|
Xt t −
(
)
1
ˆ
|
Xt t −1
ˆ
|
Xt t
ˆ
|
Xt t −1
σηt
2
194
RISK ARBITRAGE PAIRS

Y1,Y2,Y3, . . . ,Yn, the measurements, and Z1,Z2,Z3, . . . ,Zn, the predicted val-
ues from the state equation, then
measurement cost =
prediction cost =
These cost functions may be considered the measures of effectiveness of
the measurement and the state transition models. A high prediction cost in-
dicates a poor prediction model. Similarly, a high observation cost indicates
a poor observation model. If the two models must be equally effective, it
makes sense to require that the values of the two cost functions be more or
less the same.
Additionally, we also know that the Kalman estimate for the state is a
convex combination of the measured and predicted states; that is, given ki to
be the Kalman gain at the ith time step, we have
Xi = (1 – ki)Zi + kiXi
(12.9)
X
Z
i
i
i
n
−
(
)
=∑
2
1
X
Y
i
i
i
n
−
(
)
=∑
2
1
Spread Inversion
195
The discussion on model selection in the case of smoothing functions
can be viewed as a situation where we attempt to separate the signal
from noise given a sum of both. On the one hand, we can be very con-
servative and treat every kink as meaningful and separate out very lit-
tle as noise. On the other hand, we can throw the baby out with the
bathwater and oversmooth the given signal, discarding part of the sig-
nal along with the noise. The model selection criterion above provides
us with a methodology to achieve a balance between both extremes.

This dependency on the measured and predicted states requires both the
measurement model and the prediction model to be fairly precise. Having
one of them to be very precise and the other to be erroneous leads us to
overly rely on one or the other and is likely to produce a mediocre result.
Thus, in some sense there is a trade-off to be made between the observation
and prediction costs, and the reduction of one of the costs at the expense of
the other is highly undesirable.
With this motivation, we define the cost function associated with a
Kalman filter to be
cost function = measurement cost + prediction cost
(12.10)
This cost function serves to keep the system honest. If in an attempt to re-
duce the cost function, we try to reduce the prediction cost, it would be all
right as long as it does not increase the measurement cost and vice versa. The
best choice for our prediction equation is therefore the one that results in
the minimum value for this cost function.
To demonstrate the approach, let us apply it to a real-life situation. Fig-
ure 12.1 is a plot of the spread and the corresponding Kalman smoother for
various lags. The bidder in this case is McKesson Inc., and the target is HBO
196
RISK ARBITRAGE PAIRS
FIGURE 12.1
Kalman Filter Implementations (MCK-HBOC).
log(Spread)
log(Spread)
10
30
50
–3
–2
–1
0
1
2
10
30
50
–3
–2
–1
0
1
2
log(Spread)
log(Spread)
10
30
50
–3
–2
–1
0
1
2
10
30
50
–3
–2
–1
0
1
2

and Company. The exchange ratio is 0.37. The deal was announced Octo-
ber 19, 1998, and completed January 13, 1999. Notice that smaller lags tend
to follow the data more closely. Increasing the lag results in greater smooth-
ing and greater deviations from the data.
We also have a plot of the cost function as discussed for various lags. See
Figure 12.2.
Note that the minimum cost value occurs at lag 3. A visual examination
of the smoothed series for lag 3 against the series for other lags shows that
it is indeed a reasonable choice.
Thus, a low value for the lag parameter d implies a noisy set of state es-
timates, making the Kalman filter very sensitive to the observations. Alter-
nately, a high value for the lag parameter d denotes a smoother set of states
and the observations are largely ignored. The most suitable value for the lag
parameter is one that minimizes the cost function.
APPLICATIONS TO TRADING
Along with the smoothed version of the spread, at every time instant, the
Kalman filter also estimates the error standard deviation at each point. This
can be treated as error bands, about a mean estimate, similar to bollinger
Spread Inversion
197
FIGURE 12.2
Model Choice ( MCK-HBOC).
0
2
4
6
8
8
9
10
11
12
13
Model Cost

bands in technical analysis. Trading can be undertaken when the observed
spread is on the upper and lower fringes of the band.
We, however, add a note of caution. When the spread widens to the
upper fringe of the band, it may be because there is some deterioration in the
fundamentals of the merger and may not be just an aberration. Therefore,
one needs to exercise extreme caution when putting the spread on. The mat-
ter is straightforward when timing the unwind. If the observed spread is near
the bottom fringe of the band, then one can safely unwind the position and
get back into it again at a higher spread level.
Illustrated in Figure 12.3 is a plot of the spread, the Kalman smoother,
and the error bands. The bidder in this case was Alza Pharmaceuticals. The
target was Sequus Pharmaceuticals. The exchange ratio was 0.4 share. The
deal was announced October 5, 1998, and completed March 17, 1999.
Last, it is important to bear in mind that the smoothing scheme in Fig-
ure 12.3 has been set up with daily data in mind. When looking at data on
an intraday basis, there is likelihood of running into intraday effects on the
spread variance at market open and market close. One can expect that the
spread variance is high around those periods and lower during the middle of
198
RISK ARBITRAGE PAIRS
FIGURE 12.3
Kalman Smoothing with Confidence Bands (AZA-SEQU, lag 5).
0
20
40
60
80
100
120
–3
–2
–1
0
1
Log (Spread)

the day. The constant arrival of information assumption is probably not cor-
rect under such circumstances.
SUMMARY
The spread observed in the marketplace between two companies in-
volved in a merger is likely to be distorted due to other market effects
like the bid-ask spread effects and market maker inventory adjustments.
The Kalman filtering approach is a suitable smoothing technique for es-
timating the actual spread levels.
The filtered spread could be used for the risk-neutral probability and
also assist in timing executions.
FURTHER READING MATERIAL
Kalman Filter
Harvey, A. C. Time Series Models, 2nd Edition. (Cambridge, Mass: MIT Press, 1993),
pp. 82–104.
Model Choice
Kalaba, R., and T. Tesfatsion. “A Multicriteria Approach to Model Specification and
Estimation.” Computational Statistics and Data Analysis 21 (1996): 193–214.
Realized Volatility
Anderson, T. G., and others. “The Distribution of Exchange Rate Volatility.” Sym-
posia 99, Statistical Issues in Risk Management. Leonard N. Stern School of
Business, April 1999.
Spread Inversion
199

APPENDIX
Kalman Filter Design: Lag 1
The state equation of the Kalman filter is given as
The observation equation is given as
Yt = Xt + ht
The variance of Yt is calculated as described in the discussion on the obser-
vation equation. We now define
where gt = 1 – Kt, Kt is the Kalman gain as described in the standard predictor-
corrector framework. The posteriori estimate of the state, and its variance is
given as
We note that the a posterori estimate is actually a convex combination of the
a priori estimate and the observation. The value of gt as computed here en-
sures that the variance of the resulting combination is a minimum. We now
proceed to obtain a recursive relation for
. The Kalman equa-
tion for the subscript t – 1 is
Substituting for
, we have
ˆ
ˆ
ˆ
|
|
|
X
g
X
X
g
Y
t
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
−
−
−
−
−
=
−
(
) +
−
(
)
1
1
1
2
2
3
3
1
1
2
1
ˆ
|
Xt
t
−
−
1
2
ˆ
ˆ
|
|
X
g
X
g
Y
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
−
−
−
=
+
−
(
)
1
1
1
1
2
1
1
1
cov ˆ
ˆ
X
X
t
t
−
−
(
)
1
2
ˆ
ˆ
var ˆ
var ˆ
var
var ˆ
var
|
|
|
|
|
X
g X
g Y
X
X
Y
X
Y
t t
t
t t
t
t
t t
t t
t
t t
t
=
+
−
(
)
(
) =
(
)
( )
(
) +
( )
−
−
−
1
1
1
1
g
Y
Y
X
t
t
t
t t
=
( )
( ) +
(
)
−
var
var
var ˆ
|
1
ˆ
ˆ
ˆ
var ˆ
var ˆ
var ˆ
cov ˆ
, ˆ
|
|
|
|
|
|
|
|
X
X
X
X
X
X
X
X
t t
t
t
t
t
t t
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
−
−
−
−
−
−
−
−
−
−
=
−
(
) =
(
) +
(
) −
(
)
1
1
1
2
2
1
1
1
2
2
1
1
2
2
2
4
4
200
RISK ARBITRAGE PAIRS

Multiplying the above by
and evaluating the expected value, we have
Kalman Filter Design: Lag 2
In order to enhance readability, we use
and
interchangeably to de-
note the posteriori state estimate. The state equation of the Kalman filter is
obtained as a first order approximation of the Taylor expansion about the
current point. To do that, an estimate of the derivative is required. The pre-
vious design used the first difference of the previous step as an estimate of
the derivative. In this design, the derivative is estimated with two sample
points. The mean and variance of the first sample are as follows:
The mean and variance of the second sample are as follows:
The covariance between the two samples are as follows:
The minimum variance linear combination of the two samples is given by
where rt is given as
rt =
−
+
−
var(
)
cov(
)
var(
)
var(
)
cov(
)
sample 2
samples
sample 1
sample 2
samples
2
r X
X
r
X
X
t
t
t
t
t
t
( ˆ
ˆ
)
(
)( ˆ
ˆ
)
−
−
−
−
−
+
−
−
1
2
2
3
1
cov ˆ
, ˆ
+
(
)
−
−
X
X
t
t
2
3
cov(
)
cov
ˆ
ˆ
,
ˆ
ˆ
cov(
)
cov ˆ
, ˆ
var ˆ
cov ˆ
, ˆ
samples
samples
=
−
(
)
−
(
)


=
(
) −
(
) −
(
) +
−
−
−
−
−
−
−
−
−
X
X
X
X
X
X
X
X
X
t
t
t
t
t
t
t
t
t
1
2
2
3
1
2
2
1
3
E
X
X
X
X
X
X
t
t
t
t
t
t
(
)
ˆ
ˆ
var(
)
var ˆ
var ˆ
cov ˆ
, ˆ
sample 2
sample 2
=
+
=
(
) +
(
) −
(
)
−
−
−
−
−
−
2
3
2
3
2
3
2
E
X
X
X
X
X
X
t
t
t
t
t
t
(
)
ˆ
ˆ
var(
)
var ˆ
var ˆ
cov ˆ
, ˆ
sample1
sample1
=
−
=
(
) +
(
) −
(
)
−
−
−
−
−
−
1
2
1
2
1
2
2
ˆ
|
Xt t
ˆXt
cov ˆ
, ˆ
var ˆ
cov ˆ
, ˆ
|
|
|
|
|
X
X
g
X
X
X
t
t
t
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
−
−
−
−
−
−
−
(
) =
(
) −
(
)


1
1
2
2
1
2
2
2
2
3
3
2
ˆXt −2
Spread Inversion
201

Now the state equation is given as
The observation equation is given as
The variance of Yt is calculated as described in the discussion of the obser-
vation equation. We now define
gt = 1 – Kt, where Kt is the Kalman gain as described in the standard predictor-
corrector framework. The Kalman equations providing the minimum vari-
ance linear estimate are as follows:
We now proceed to obtain the recursive relation for
. The
Kalman equation for subscript t – 1 is as follows:
Substituting for
, we have
ˆ
|
Xt
t
−
−
1
2
X
g
X
g Y
t t
t
t
t
t
t
|
|
ˆ
−
−
−
−
−
=
+
−
(
)
1
1
1
2
1
1
cov ˆ
, ˆ
X
X
t
t
−
−
(
)
1
2
var ˆ
var ˆ
var
var ˆ
var
|
|
|
X
X
Y
X
Y
t t
t t
t
t t
t
(
) =
(
)
( )
(
) +
( )
−
−
1
1
ˆ
ˆ
|
|
X
g X
g Y
t t
t
t t
t
t
=
+
−
(
)
−1
1
g
Y
Y
X
t
t
t
t t
=
( )
( ) +
(
)
−
var
var
var ˆ
|
1
Y
X
t
t
t
=
+
ˆ
η
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
var ˆ
var ˆ
|
|
|
X
X
r X
X
r
X
X
X
r X
r X
r X
X
r
X
t t
t
t
t
t
t
t
t
t t
t
t
t
t
t
t
t t
t
t
−
−
−
−
−
−
−
−
−
−
−
−
=
+
−
(
) +
−
(
)
−
(
)
=
+
(
)
+
−
(
)
−
−
(
)
(
) =
+
(
)
1
1
1
2
2
3
1
1
2
3
1
2
1
1
1
1
2
1
1
(
) +
−
(
)
(
) +
−
(
)
(
)
+
+
(
)
−
(
)
(
)
−
+
(
)
−
(
)
(
)
−
−
(
)
−
(
)
−
−
−
−
−
−
1
2
1
2 1
1
2
2 1
1
2 1
2
1
2
2
2
3
1
2
1
3
r
X
r
X
r
r
X
X
r
r
X
X
r
r
t
t
t
t
t
t
t
t
t
t
t
t
t
t
var ˆ
var ˆ
cov ˆ
, ˆ
cov ˆ
, ˆ
cov ˆX
X
t
t
−
−
(
)
1
3
, ˆ
202
RISK ARBITRAGE PAIRS

Multiplying the above by
and evaluating the expected value, we have
Multiplying by
and evaluating the expected value, we have
Kalman Filter Design: Lag d ( d >= 3)
To enhance readability, we use
and
interchangeably to denote the
posteriori state estimate. The slope is estimated as the mean of the last d
slope samples. This is given as
The state equation is therefore
The state variance is given by
1
1
1
2
1
2
1
+




(
) +
(
)
−
−−
d
X
d
X
t
t
d
var ˆ
var ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
ˆ
|
|
X
X
X
X
d
X
d X
d X
t t
t
t
t
d
t t
t
t
d
−
−
−
−−
−
−
−−
=
+
−
(
)
=
+




−
1
1
1
1
1
1
1
1
1
1
ˆ
ˆ
X
X
d
t
t
d
−
−−
−
1
1
ˆXt
ˆ
|
Xt t
cov ˆ
, ˆ
r
X
X
t
t
t
−
−
−
−
−
(
)
(
)]
1
3
4
1
cov ˆ
, ˆ
cov ˆ
, ˆ
var ˆ
X
X
g
r
X
X
r
X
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
−
−
−
−
(
) =
+
(
)
(
) +
−
(
)
(
) −
[
1
3
1
1
2
3
1
3
1
1
2
ˆXt −3
cov ˆ
, ˆ
r
X
X
t
t
t
−
−
−
−
−
(
)
(
)]
1
2
4
1
cov ˆ
, ˆ
var ˆ
cov ˆ
, ˆ
X
X
g
r
X
r
X
X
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
−
−
−
−
(
) =
+
(
)
(
) +
−
(
)
(
) −
[
1
2
1
1
2
1
2
3
1
1
2
ˆXt −2
ˆ
r
X
g
Y
t
t
t
t
−
−
−
−
−
−
(
)
] +
−
(
)
1
4
1
1
1
1
ˆ
ˆ
ˆ
|
X
g
r
X
r
X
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
−
−
−
=
+
(
)
+
−
(
)
−
[
1
1
1
1
2
1
3
1
1
2
Spread Inversion
203

the assumption being that
and
are not correlated. The observa-
tion equation is given as
The variance of Yt is calculated as described in the discussion of the obser-
vation equation. We now define
The Kalman equations providing the minimum variance linear estimate are
as follows:
ˆ
ˆ
var ˆ
var ˆ
var
var ˆ
var
|
|
|
|
|
X
g X
g Y
X
X
Y
X
Y
t t
t
t t
t
t
t t
t t
t
t t
t
=
+
−
(
)
(
) =
(
)
( )
(
) +
( )
−
−
−
1
1
1
1
g
Y
Y
X
t
t
t
t t
=
( )
( ) +
(
)
−
var
var
var ˆ
|
1
Y
X
t
t
t
=
+
ˆ
η
ˆXt
d
−−
1
ˆXt −1
204
RISK ARBITRAGE PAIRS

205
A
Aggressive trading, 160
Akaike information criterion (AIC),
27–29
Alza Pharmaceuticals, 198
American Home Products (AHP),
180
Analysis step, 24, 25
APT. See Arbitrage pricing theory
Arbitrage pricing theory (APT),
39–42, 75
Arcsine law, 113
ARMA model, 124–125
ARMA process, 21–22
Arrow-Debreu theory, 172, 173, 177,
187
Asset returns, 3–5
Autocorrelation, 15
Autoregressive process (AR), 19–21
B
Band design, 119
BARRA model, 38
Baruch, Bernard, 141
Berkshire Hathaway, 182–183
Beta, 3–5, 37
Bias, 25
Bidder firm, 142
Bidder stock, 144
Bipartite graph, 157
Boesky, Ivan, 141
Bonds, issuing, 139
Bootstrap technique, 114, 116
Bounds, on position size, 163–165
Box, George, 14
Box-Jenkins approach, 15
Broker, 151
Brownian motion, 113, 163–164
Buffett, Warren, 182
Burmeister, Ibbotson, Roll, and Ross
(BIRR) model, 38
C
Cantor, 79
Capital Asset Pricing Model (CAPM),
3–5, 37
asset returns, 3–5
beta, 3–5
market portfolio, 3
security market line (SML), 3–4
Capital structure, 139
CAPM. See Capital Asset Pricing
Model
Cash amount, in a deal, 142, 144
Chinesing, 154
Chi-square merit function, 110–111
Close-close method, 111
Cohn, Harry, 141
Cointegration, 75–79
application of, 80
coefficient, 118
common trends model, 87–90
error correction, 76–77
Collars, 145
Common drift, 99
Common factor risk, 44–46
Common factor spread, 98–99
Common trends cointegration model,
87–90
Common trends model, 77
and APT, 90–93
Compaq Computers Company (CPQ),
154–155
Complexity theory, 79
Index

Conditional mean, 19
Conditional variance, 19
Conservative trading, 160
Control theory, 52
Corporate events, 139
Correlation, 13
Correlogram, 15
Cost function, 133
Covariance, 12
Covariance matrix, 41–44
D
Deal, 141
process, 141–142
spread, 145–147
Debt, issuing, 139
Definitive agreement, 141
Deviations from ideal conditions,
97–99
Differencing, 24–25, 76
Dinic’s algorithm, 168–170
blocking flow, 168
flow augmenting paths, 168
residual graph, 168
steps in algorithm, 168, 170
Discretization effect, 129
Distance measure, 93–94
formula, 94
interpreting, 94–97
calculating angle between two
vectors, 95–96
geometric interpretation, 96–97
Dollar neutral portfolio, 6
Dual, of a linear program, 156, 158
E
Eigen portfolios, 38
Eigen value decomposition, 103
Engle, Robert F., 76, 105
Equilibrium price, 60–61
Equilibrium value, 118
Equity, issuing, 139
Ergodicity, 126–127
Error correction, 76–77
Event risk management, 185–186
Exchange offers, 140
Exchange ratio, 144–146
Execution
during pricing period, 161–166
verifying, 155–160
F
Factor covariance matrix, 42
Factor exposure matrix, 42
Factor models, 37–51
applications, 44–50
calculating risk on portfolio,
44–47
calculation of portfolio beta,
47–49
tracking basket design, 49–50
arbitrage pricing theory, 39–42
covariance matrix, 42–44
fundamental, 38
macroeconomic, 38
parameters, 42
sensitivity analysis, 50
statistical, 38
Fibonacci numbers, 63
Fibonacci retracements, 54
Fixed ratio stock exchange, 144
Fixed value stock exchange, 144
Forecasting, 24–25
Ford, 156
Fulkerson, 156
Fundamental factor models, 38
G
Gaussian distribution, 16
Gaussian white noise, 16
Gaussian white noise series, 120
General Electric, 30
Generalized auto-regressive conditional
heteroskedascity (GARCH),
124, 125
General Re, 182–183
Geometric interpretation, 96–97
Golden mean ratio, 63
Goodness of fit vs. bias, 25–26
Granger, C.W., 76, 105
Granger representation theorem, 76
Gruss, Joseph, 141
206
INDEX

H
HBO and Company, 196–197
Hedge, 10, 48, 151, 161, 162
Hedge ratio, 48, 49
Heuristics approach, 86
Hewlett Packard Company (HWP),
154–155
Historic volatility, 64
I
Implied probability
of deal success, 172
of merger success, 172
Indexing, 81
Induction, 79
Innovation, 22
Information theory, 27, 179
Intel Corporation (INTC), 146, 147,
148
INTC-LEVL, 183
Integer linear program, 156
J
Jenkins, Gwilym, 14
K
Kalman, R.E., 53
Kalman filter/filtering, 52–69, 189–
190, 192, 194, 196, 197
applications to trading, 197–199
applying, 193–194
design, 200–204
filtering the random walk, 60–64
application to S&P index, 64–67
formulas, 69
Kalman filter, 53, 54–57
observation innovation, 56
scalar Kalman filter, 57–60
system state concept, 53
Karp, Richard, 79
Kirchoff’s law, 59
L
Lagged values, 23, 196–197
Lazy allocation algorithm, 170
Least squares criterion, 111
Level Communications (LEVL), 146,
147, 148, 183
Levy, Gustave, 141
Levy, P., 113
Lewis, Salim, 141
Linear programming, 158
Linear relationship, 106–107
Long–short portfolio, 6–7
M
Macroeconomic factor models, 38
Market implied merger probability,
171–188
implied probabilities and Arrow-
Debreu Theory, 178
multistep model, 177–180
reconciling theory and practice,
180
risk management 184–186
event risk management, 185–186
VAR measurement, 184–185
single-step model, 175–177
Market neutral portfolios, 5
Market neutral strategy, 5–7
dollar neutral portfolios, 6
long–short portfolio, 6–7
market neutral portfolios, 5
mean-reverting behavior, 5–6
zero beta portfolio, 5–6
Market portfolio, 3
Markowitz approach, 40
Mark Twain, 127
Married puts, 166
Martingales, 23, 30
Max-flow formulation/problem,
158–159
Max flow–min cut theorem, 156
Maximization of profits, 118
Maximum entropy methods (MEM
methods), 132
Maximum likelihood criterion, 26
Maximum value of Brownian motion,
163
McKesson Inc., 196
Mean, 12
Mean drift, 99, 100, 104, 119, 136
Index
207

Mean reversion, 24
Mean-reverting behavior, 5–6
Mergers, 140
boom, 141
“Mining syndrome,” 43, 50
Mispricing, 74
Mixture Gaussian distribution,
123–124
Model choice, 26–29
Model error, 99
Modeling stock prices, 30–32
Model selection, 194–197
Modern Control Theory, 53
Monsanto Corp. (MTC), 180–181
Morgan Stanley, 73
Moving average process (MA), 17–19
Multifactor approach, 107–108
Multifactor models. See Factor models
Multiple threshold design, 135–136
Multistep model, 177–180
N
Newbold, P., 105
Newell Company, 180
New Jersey Holding Company Act,
140
Noise, 189
Nonparametric approach, 126–130
Nonstationary time series, 23, 79
Normal distribution, 16
NP completeness, 79
O
Observation equation, 192–193
Ohm’s law, 59
Order, specifying, 152–155
Ordinary least squares, 108, 111
P
Pair selection in equity markets,
85–103
common trends cointegration model,
87–90
common trends model and APT,
90–93
distance measure, 93–94
interpreting, 94–97
reconciling theory and practice,
97–102
deviations from ideal conditions,
97–99
model error, 99
numerical example, 99–102
stationarity of integrated specific
returns, 97
Pairs trading, 8–9
described, 74–75
history of, 73–74
risk arbitrage pairs, 8, 9
spread, 8
statistical arbitrage pairs, 8, 9
strategy, 83–84
Parity relationship, 8, 79, 123, 125,
145
Portfolio
beta, calculation of, 47–49
calculating risk, 44–47
Positive definite, 42
Prediction-correction method, 55
Prediction equation, 190–192
Prediction step, 24, 25
Preprocessing step, 24–25
Pricing period, 144
Probability formulas, 12–13
R
Random walk process, 22–24
Random walk series
filtering, 60–64
applied to S&P index, 64–67
Ratio, 8, 9, 39, 97, 121, 153, 161
Recapitalizations, 139
Recursive least squares method,
62
Regression, 108–109
Regression approach, 108–112
Regularization, 130–135
Relative pricing, 74
Residual component, 4, 5
Residual time series, 6, 108, 112,
115–116
Rice, S.O., 113, 114, 125
Risk, 39–40
common factor risk, 44–46
208
INDEX

diagram, 41
specific, 44, 46
Risk arbitrage mechanics, 139–150
capital structure, 139
corporate events, 139
deal process, 141–142
deal spread, 145–147
history of risk arbitrage, 140–141
quantitative aspects, 149
trading strategy, 147–149
transaction terms, 142–145
collars, 145
fixed ratio stock exchange, 144
fixed value stock exchange, 144
stock and cash exchange, 144–145
Risk arbitrage pairs, 8, 9
Risk management, 184–186
Risk neutral probabilities, 172
Risk on portfolio, calculating, 44–47
r-squared measure, 105
Ross, Stephen A., 39
Rubbermaid Corporation, 180
S
Score/distance measure, 86–87
Securities and Exchange Commission
(SEC), 142
Security market line (SML), 3–4
Selling short, 166–167
Sensitivity analysis, 50
Sequus Pharmaceuticals, 198
Shannon, Claude E., 179
Sharpe, William T., 3
Sharpe ratio calculations, 136
Short sale, 151–152
indicator, 154
Signal-to-noise ratio (SNR), 98, 104,
113, 119, 136
Single-step model, 175–177
Specific risk, 44, 46
Specific spread, 92–93
Specific variance matrix, 42
Spinoffs, 139
Sports Authority (TSA), 181
Spread, 8, 74, 80, 118
deal, 145–147
dynamics, 118, 122–128
valve, 153
volatility, 185
Spread inversion, 189–199
applications to trading, 197–199
applying Kalman filter, 193–194
model selection, 194–197
observation equation, 192–193
prediction equation, 190–192
Spurious regression, 105
Standard & Poor (S&P) index, 64–67
Stationarity of integrated specific
returns, 97
Stationary time series, 79
Statistical arbitrage pairs, 8, 9
trading, history of, 73–74
Statistical factor models, 38
Stock, James H., 77, 79, 104
Stock and cash exchange, 144–145
Stock prices, modeling, 30–32
System state transition, 53
T
Target firm, 142
Target stock, 144
Target stock quantity, 154
Tartaglia, Nunzio, 73, 74
Technical analysis, 53, 54, 198
Tender offer, 139–140
Threshold level, 128
Threshold value, 127
Tikhonov-Miller regularization, 132
Time-based stops, 136
Time series, 14–36
autocorrelation, 15
correlogram, 15
defined, 15
defined, 14
forecasting, 24–25
goodness of fit vs. bias, 25–26
model choice, 26–29
modeling stock prices, 30–32
time series models, 16–24
autoregressive process (AR),
19–21
general ARMA process, 21–22
moving average process (MA),
17–19
Index
209

Time series (cont.)
random walk process, 22–24
white noise, 16–17
types of, 14
deterministic, 14
probabilistic, 14
stochastic, 14
Tracking baskets, 81
design, 49–50
Tracking error, 49, 81
Tradability, testing for, 104–117
linear relationship, 106–107
multifactor approach for
estimating, 107–108
regression approach for
estimating, 108–112
testing residual for tradability,
112–118
Trade execution, 151–167
broker, 151
execution during pricing period,
161–166
bounds on position size, 163–165
short sale, 151–152
short selling, 166–167
specifying the order, 152–155
action, 153
bidder and target tickers, 153
ratio and cash amount, 153
short sale indicator, 154
spread value, 153
target stock quantity, 154
verifying the execution, 155–160
Trading design, 118–136
ARMA model, 124–125
band design for white noise,
118–122
hidden Markov ARMA models,
125–126
mixture Gaussian distribution,
123–124
multiple threshold design, 135–136
nonparametric approach, 126–130
regularization, 130–135
Tikhonov-Mille, 132
Sharpe ratio calculations, 136
spread dynamics, 118, 122–128
time-based stops, 136
Trading strategy, 82–83, 147–149
V
Value at risk (VAR), 172
measurement, 184–185
Variance, 12
Vectors, 95–96
Venetor Group, 181
Volatility, 5, 44, 64, 102, 108,
123–124, 172
historic, 64
implied, 166, 172
realized, 192–193
Volume weighted average price
(VWAP) price, 112
W
Walk away right, 145
Watson, Mark W., 77, 79, 104
Weighted least squares, 111
Weiner, Nobert, 14
Weiner filtering, 14, 22, 189
White noise, 16–17, 121
band design for, 118–122
Gaussian series, 120
Wilshire Atlas model, 38
Wyser-Pratt, Eugene, 141
Z
Zero beta portfolio, 5–6
Zero crossing, 24, 112–114
rate, 113–114
Rice formula for, 113–114
210
INDEX
