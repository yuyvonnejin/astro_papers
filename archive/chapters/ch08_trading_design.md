# Chapter 8: Trading Design

**Part 2: Statistical Arbitrage Pairs**

*Pages 131-149*

---

118
INTRODUCTION
In the discussions so far, we have established that a key requirement for
pairs trading is the existence of an equilibrium relationship between the log
price series of two stocks. We also discussed that the equilibrium relationship
is characterized by two quantities: the cointegration coefficient and the equi-
librium value. Once they are known, they can be used to construct the lin-
ear combination of the log prices of the two stocks, which is referred to as
the spread. Pairs trading is a bet on the mean reversion property of the
spread. When we make the determination that the spread has diverged suf-
ficiently from the equilibrium value, we enter into an appropriate position in
the two stocks, betting that the divergence will correct itself, and the spread
would revert back to equilibrium. It is therefore important for us to explic-
itly define what would qualify as a sufficient divergence of the spread value
from equilibrium for us to consider entering into a trade. The explicit spec-
ification of the divergence level enables us to boil down the actual trading of
the spread to an unambiguous set of simple rules, which we will also refer
to as trading signals. Obviously, the proper design of trading signals has a
strong bearing on the profit loss picture and is therefore an important topic
for discussion.
Let us look at what we would need in order to design the trading rules.
Well, if the dynamics of the spread are known, then we can design our trad-
ing signals in an appropriate fashion. So, what do we know about the dy-
namics of spreads? For one, we can expect all of them to be highly mean
reverting, since that is the criterion we used to choose the pairs in the first
place. Let us assume for the sake of argument that all spreads are stationary
ARMA processes. ARMA processes are mean reverting in nature and there-
fore do not violate the basic requirement we set forth for a pair to be trad-
able. So, now it is clear that the spread can at a minimum be drawn from a
rich repertoire of ARMA processes and can therefore have dynamics that are
wide and varied. We will discuss the different kinds of spread dynamics that
CHAPTER8
Trading Design

we may encounter and the ramifications they hold in the process of design-
ing trading signals.
The driving principle in the design of trading rules is the maximization
of profits. The right choices could end up altering the profit picture dramat-
ically. It is therefore important to have a robust approach to the design of
trading rules. Also, as noted earlier, the dynamics of the spread have a wide
and varied repertoire. Under the circumstances, it would seem most appro-
priate if we had different design methods for different classes of spreads,
each method tailored to its class, would it not? However, that need not be
the case. We propose here an approach to the design of trading rules whose
main feature is its one-size-fits-all quality. The methodology may be applied
to all spreads regardless of their dynamics, thus making the approach very
attractive.
The game plan for the following material is to start with a simple
example. We consider a white noise series and design trading rules for it.
This will help to familiarize us with the underlying principles behind the de-
sign process. We follow this by discussing various classes of spread dynam-
ics and the possible ways to model them. We then present our approach for
the determination of trading signals.
BAND DESIGN FOR WHITE NOISE
Let us discuss the design of trading signals when the spread in question can
be modeled as a white noise series. As noted earlier, the general principle in-
volved in trading a spread is to put on a trade upon deviation from the equi-
librium value and unwind the trade when equilibrium is restored. However,
the actual implementation of the general principle could be wide and varied.
On the one hand, we can adhere closely to the general principle put on
a spread position on a deviation of ∆from the equilibrium value and liqui-
date the position upon mean reversion. On the other hand, we could say that
the spread swings equally in both directions about the equilibrium value and
unwind the trade when it deviates by ∆in the opposite direction. The argu-
ment for it would be that this reduces the trading frequency by a factor of
two. Given that stocks have a bid-ask spread, we would incur a trading slip-
page every time a trade is executed. Reducing the trading frequency reduces
the effect of this slippage. The argument against it would be that this reduces
the trading frequency by a factor of two and increases the holding period in
the trade. This of course exposes us to mean drift, which was discussed in
earlier chapters and may not be well suited to trade spreads with a lower
quality of signal-to-noise ratio.
Another point to take into consideration in the trading process is the
amount of inventory we are willing to hold on a spread. On one end of the
Trading Design
119

spectrum, we could observe the spread at regular time intervals and put on
a position whenever we spot a deviation, regardless of the current holdings
in inventory relying on the statistics of the spread series to control our in-
ventory. On the other extreme, we could limit our exposure to one spread
unit;1 that is, if we currently have one unit of spread in inventory, then even
if we observe a deviation in the same direction, we do not add on to our po-
sition. However, if the spread deviates in the opposite direction, we close out
our current position and enter into a new spread position in the opposite di-
rection of our original holdings. Practical trading is probably somewhere be-
tween the two extremes.
Given the different trading styles, it would be natural to require that
trading rule design be tailored to the specifics of each trading style. Fortu-
nately for us, though, the specifics of the trading style do not matter in the
determination of ∆to maximize profits. To see that more clearly, let us now
walk through the process of determining the value of ∆when the spread is a
Gaussian white noise series.
The Gaussian white noise series is a series of drawings from a Gaussian
distribution. We buy one unit of the spread whenever we observe that the
spread has a value less than or equal to –∆. Similarly, we sell one unit of the
spread when we observe a value greater than or equal to ∆. The probability
that a white noise process at any time instant deviates by an amount greater
than or equal to ∆(∆being positive) is determined by the integral of the
Gaussian process, which is 1–N(∆). Therefore, in T time steps we can expect
to have T
instances greater than ∆. Similarly, the probability of
the value being less than or equal to –∆is given by N(–∆). Now, owing to the
symmetry of the Gaussian process N(–∆) = 1 – N(∆) and therefore the num-
ber of instances, we expect the value of the spread to be less than or equal
to –∆is also T(1–N(∆). Thus, in a time span of T units we can expect to have
bought and sold the spread on an average of T
times. The profit
on each buy and sell is 2∆. A measure of profitability for trading in the
time period T is therefore (profit per trade × number of trades); that is,
.2 Also, note that even if we were to liquidate our positions at
equilibrium value, the measure of profitability would remain the same.
Now the problem of band design boils down to determining the value of
∆that maximizes
. Figures 8.1a and b are plots of such a func-
tion. On the x-axis is the value of ∆as measured in terms of the standard de-
viation of the normal density about the mean. The y-axis is a plot of the
∆
∆
1 −
(
)
N( )
2
1
T
N
∆
∆
−
(
)
( )
1 −
(
)
N( )
∆
1 −
(
)
N( )
∆
120
STATISTICAL ARBITRAGE PAIRS
1A unit of spread is determined by the average volume per trade in the two stocks and
the ratio between them.
2Note that this is not the actual percentage profit as measured in conventional terms.
If we do assume that we have relatively deep pockets and wish to maximize the dol-
lar yield, then the measure as described here is appropriate.

function value. Note that the maximum occurs at 0.75s. This would be the
value that maximizes the profit.
Let us now consider the case where we restrict the inventory held at any
time to one spread unit. The spread unit for our purposes is a fixed quantity
of shares for the two stocks in the appropriate ratio as defined by the coin-
tegration coefficient. Naturally, this quantity is dictated by the average trade
volume of the two stocks comprising the pair.
When the spread value is more than delta and we are long one unit of
spread, we sell two spread units: one to unwind the long spread position and
another to have short position on the spread. The results of the analysis as
already described still hold in this case. To check that this is true, we ran a
simulation using 5,000 white noise realizations and calculated the profits for
Trading Design
121
FIGURE 8.1A
White Noise Threshold Design.
Amount of Sigma Away from Mean
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
1.8
2.0
0.0
Profit Value
0.1
FIGURE 8.1B
Threshold Simulation with Unit Inventory Constraint.
Amount of Sigma Away from Mean
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
1.8
2.0
0
Profit Value
300
600
900

different values of ∆, assuming that we trade exactly in the manner de-
scribed. The plot of the profit against different values of ∆is shown is Fig-
ure 8.1b. Note that it is identical to the curve in Figure 8.1a. We can
therefore safely conclude that the inventory constraints do not matter in the
process of deciding the value of ∆.
Now that we understand the principles underlying the design process,
it would be a good time to discuss its limitations as well. Note that there is
an implicit assumption that the stocks would be uniformly liquid at all lev-
els of divergence of the spread from equilibrium. This, of course, is far
from reality. It may be that due to liquidity issues the value of delta at
which the spread may be put on in size could be lesser than the one sug-
gested by this approach. That would then be the true delta at which the
profits are maximized.
This leads us to our next peeve about this approach. It says nothing at
all about position size. It seems as though we could keep adding on to a pairs
position and make unlimited profit when the spread converges. Needless to
say, it would be naive to believe that would be the case. To see why, consider
the following. By engaging in pairs trading, we are contributing to the mar-
ket forces that cause the convergence of the spread. We need to make sure
122
STATISTICAL ARBITRAGE PAIRS

3A fine term coined by theoretical physicists in an era where the average physicist was
expected to toil at the laboratory conducting real experiments.
that at no point in time the spread position size gets to a point where we be-
come the dominant force contributing to the convergence. If that happens,
then it becomes difficult to unwind the position without a substantial slip-
page. Any gains we make in the spread will be lost in the slippage. It is there-
fore important to recognize that there is a physical limit to which we could
increase the size of the pairs position, even though the design process says
nothing in that regard.
So, what do we make of the design process when it does not handle
these issues? A good way to look at the results of the design process is that
in the absence of any information whatsoever and having to deal with mak-
ing decisions in a vacuum, the results of design process serve as a strong
guideline to aid in the process of designing trading rules. We now move on
to some reflections on spread dynamics.
SPREAD DYNAMICS
The purpose of this section is to demonstrate that the modeling of the spread
in parametric terms could indeed get complex. To get an idea of the plausi-
ble range of models for spread dynamics, we will engage in a series of what
we shall call “Thought Experiments.”3 We will look at some empirical ob-
servations and the implications they bear for us when attempting to model
spread dynamics. We will start with the simplest case of Gaussian white
noise and reason our way toward more complicated models.
Case 1: Mixture Gaussian Model
We can expect a white noise time series for the spread to occur when trad-
ing security pairs that have a strict parity relationship. An example of this is
index arbitrage, which involves trading the S&P futures against the index.
But is it reasonable to expect the white noise to be strictly Gaussian? Gauss-
ian white noise would mean the value of the spread at any point in time is
drawn from a fixed Gaussian distribution. But the trading of securities is
more brisk around the open and close. This causes increased volatility
around these times. Hence, it would not be too much of a stretch to expect
the spread series to also exhibit higher volatility around these times. We can
therefore extend the white noise model by asserting that the white noise
spread values are drawn from Gaussian distributions with higher standard
deviations around the market open and close and a relatively low standard
deviation around midday.
Trading Design
123

In addition to that, let us now bring into consideration the empirical ob-
servation of GARCH effects in the volatility of individual stock returns.
GARCH is an acronym for generalized auto-regressive conditional het-
eroskedascity. There is a huge body of literature on it and its ramifications
for options pricing. To describe the phenomenon from a modeling perspec-
tive, let us consider a time series whose value at any point is drawn from a
Gaussian distribution. If the distribution is fixed, we would have Gaussian
white noise. However, we could allow for the variance of the distribution
used at each point in time to vary. In fact, we go even further and prescribe
that the variance of the distribution must follow an ARMA time series. If we
do that, we now have a GARCH process. Although GARCH processes have
been observed and recorded for individual stocks return series and not for
spreads, we assert that it is definitely within the realm of plausibility that
white noise spreads could exhibit the GARCH property.
In any case, to summarize the discussions so far, it seems as though it
would be more realistic to model white noise spreads as values drawn from
normal distributions but with standard deviations that are dependent on
time. The overall distribution of the spread values in this case may be re-
ferred to as a mixture Gaussian distribution.
So, how do we design the trading rules in this case? The solution may
be to resort to multiple threshold levels instead of one to maximize partic-
ipation in the markets at times of both high and low volatility. We would
then need to estimate the component Gaussian distributions and design the
levels for each one of them. An alternate approach would be to do a dy-
namic estimation of the volatility using say Kalman filtering methods and
let the levels vary with time.
Case 2: ARMA Model
Now let us consider the case of a stock that has just experienced a news
event. We can expect the stock to trade in increased volumes with higher
prices leading to higher prices or lower prices leading to lower prices, de-
pending on the nature of the news event. In other words, we could expect
stock prices to exhibit a momentum-like behavior. If this stock were to be
paired up with another stock for pairs trading and the news event was spe-
cific to the particular stock, it would definitely not surprise us to see the mo-
mentum in the stock price series manifest itself as momentum in the spread
series. In other words, we expect to see some correlation between consecu-
tive values of the spread leading to a meaningful autocorrelation function
and therefore an ARMA series for the spread.
So, how do we design our trading rules in this case? The underlying
principles remain the same. Any choice for the threshold level has a profit
per trade associated with it. If we know the rate at which the threshold level
is crossed, we can determine the expected number of trades. The total ex-
124
STATISTICAL ARBITRAGE PAIRS

pected profit is then easily calculated by multiplying the number of trades
with the profit per trade. This calculation can be done for different thresh-
old values, and the value that yields the maximum profit is chosen as the
threshold.
The preceding approach necessitates that we know somehow the rate of
crossing of a particular level for an ARMA series. Luckily for us, the prob-
ability or rate of zero crossing or level crossing for an ARMA process may
be calculated using Rice’s formula. Armed with this information, we can
now say that we are ready to handle spreads modeled as ARMA processes.
Case 3: Hidden Markov ARMA Models
Recall that the ARMA series is a linear combination of past white noise re-
alizations. Traditionally, the white noise series used in the construction of
ARMA series are assumed to be Gaussian. But from our earlier discussion
involving securities that enjoy a strict parity relationship, we expected the
spread to be a mixture Gaussian white noise. It is therefore not much of a
stretch to speculate that the underlying white noise series in the ARMA case
to also be a mixture Gaussian white noise series and exhibit GARCH-like
properties.
The most generalized model to cover these cases could be to say that the
underlying white noise series is generated by drawing a sample from a
Gaussian distribution. The Gaussian distribution is at a given time instant,
however, chosen by rolling the dice. Better still, we say that the exact distri-
bution to use is decided by a Markov process. A Markov process is a process
where the set of outcomes of the dice rolling is dependent on the current dis-
tribution. After the distribution is decided, we then use it to draw the white
noise realization. Note that the white noise generation in this case is a two-
step process. The first step decides the distribution to sample from, and the
second step actually draws a sample from the distribution. Models of this
kind have been used in speech processing and are termed hidden Markov
models. The parameters of such models may be evaluated using the popular
Baum-Welch algorithm.
Our model construction process is not done as yet. Once the white noise
process is generated using the mechanism just described, we construct an
ARMA process by taking linear combinations of the past white noise real-
izations at each time step. (Whew!) Note that the modeling process described
in this section is actually a synthesis of the models described in the two ear-
lier sections.
So, how do we decide the threshold values in this case? As a matter of
fact, at this level of complication there are no known methods as of now to
evaluate the zero-crossing or level-crossing rates other than by way of sim-
ulation. One could extract the model parameters from the existing sample
and generate time series data using these parameters. The profit potential of
Trading Design
125

a threshold value is then estimated by simulating trades on the generated
data. The profits thus calculated could then be used to determine the opti-
mal value for the threshold.
Commentary
Reflecting on the deliberations so far, it appears that the closer we wish to
model the spread to reality, the more complicated the models get. The com-
putational methods used in these situations in turn get increasingly involved.
It seems that it would be quite a formidable challenge to simplify the ap-
proach, does it not? Then again, it may be that we are not looking at the
problem with the right perspective. Let us therefore restate what we wish to
accomplish.
The purpose of the whole exercise is to come up with a reasonable and
reliable approach to decide the threshold values. So far, the assumption has
been that in order to design the threshold values it is necessary to know the
dynamics of spread behavior intimately and have parametric models (mod-
els where knowledge of a few parameters gives us a complete description of
the dynamics) describing their behavior. That, however, need not be the
case. We would remain happy campers if we could come up with a reason-
able band design without having to worry about modeling the dynamics of
the spread using parametric models. So, for our purposes we resort to non-
parametric methods where we estimate the profit profile function directly
from the sample realization of the spread; that is, the spread series observed
in the recent past. Obviously, it does not require much persuasion to sub-
scribe to the argument that we get more of the proverbial bang for the buck
on adopting the nonparametric approach.
As mentioned earlier, the idea in the nonparametric approach is to esti-
mate the profit function directly from the sample realization of the spread.
This would preclude us from having to use relatively involved computa-
tional schemes to estimate the parameters of the model had we gone the
parametric route. But we have only one sample realization, and so relying
completely on this realization would bias our results too much to this real-
ization. We address this issue of bias and describe a reasonable method for
threshold design in the following section, nonparametric approach.
NONPARAMETRIC APPROACH
One of the key issues that relate to estimating the profit function directly is
the size of the spread sample. The larger the size of the sample the more con-
fident we can be that the sample truly represents all aspects of the behavior
of the spread. The statement above has in it a built-in assumption of ergod-
126
STATISTICAL ARBITRAGE PAIRS

icity. Ergodicity has a rigorous mathematical definition and proof, but for
our purposes, it may be simply stated as follows: A large sample size is ef-
fectively equivalent to having multiple realizations of the series of smaller
sample sizes. Therefore, with large sample sizes for the spread, we can be
reasonably confident that the effects of bias to the sample at hand have been
mitigated.
However, a large sample size may be a luxury that we are not afforded.
Recall that the spread dynamics are directly linked to the fundamentals of
the firm and its valuation. These fundamentals are dynamic and continue to
evolve with time. Therefore, the observations of the spread far back in the
past may or may not be of significance, depending on whether the funda-
mentals of the firms involved remained more or less the same. It is therefore
likely that we may find ourselves in a situation where we need to estimate
the profit function from a relatively small sample data set.
We will soon describe the steps to overcome this issue and propose an
approach to evaluate a close approximation to the profit function. To con-
vince the skeptical reader that this approach actually produces reasonable
results, we will apply the approach to the white noise case. We already
know the true functional form of the profit in the white noise case and
therefore the true optimal value for the threshold. The threshold value esti-
mated using this approach can now be compared with the true value, thus
providing us with a validation of the nonparametric approach suggested.
Trading Design
127
THE PROOF OF THE PUDDING
In the Mark Twain classic A Connecticut Yankee in King Arthur’s
Court, Merlin, the wizard in Arthur’s court claims to have the ability
to foresee things and know the unknown. The Yankee, pragmatic as he
is, challenges Merlin to guess what he (the Yankee) is holding in his
hand. As the Yankee knows what he is holding in his hand, this would
serve as a ready test case to verify Merlin’s claim.
In fact, the idea of the proof of the pudding is in the eating is
standard fare in the area of signal processing to demonstrate the effi-
cacy of an estimation algorithm. A sample data set for which the pa-
rameters are known is submitted to the estimation algorithm. The
performance of the estimation algorithm is measured by how closely
the algorithm guesses the known true value of the desired parameters.
In this case, we apply the approach to the white noise case. The value
obtained from the estimation can be compared with the true value to
provide us some evidence of the efficacy of the approach.

We now begin the description of our approach. Note that we could
choose a threshold level anywhere in the continuous range from zero to any
large positive number. As a first order of business, we reduce the continuum
of choices to a finite set of discrete choices for the threshold level. This is be-
cause from a trading perspective, discretization of the levels makes a lot of
sense. To convince ourselves of that, let us consider the situation where we
calculate the observed spread using the last traded price in both the securi-
ties. Even though the spread is calculated that way, we can typically expect
to buy a security on the bid price and sell the other on the offered price. The
implication is that we may have to be willing to give up the bid-ask spread
in both the stocks when putting on the spread. This is called slippage in the
process of trading. Now let us consider two candidate threshold levels that
are spaced very close to each other. Note that if the spacing between them is
less than slippage costs, then as far as trading goes, the two levels are virtu-
ally indistinguishable. Therefore, it does make sense to have the candidate
threshold levels apart by at least the estimated slippage on trading.
Having established the candidate threshold levels that extend symmet-
rically above and below the mean value of the spread series, we are now
ready to start the process. We begin with a simple count of the number of
times the spread exceeds a particular threshold. When the threshold is above
the mean, this is the number of times the spread is greater than the thresh-
old. Similarly, when the threshold is below mean, it is the number of times
it is the number of times the spread value is below the threshold. This count-
ing method mimics the trading style where we put on a spread position
whenever we observe that the threshold has been exceeded and liquidate the
position when we hit the mean value. If we go with the assumption that the
spread moves are symmetric about its long run mean value, we can margin-
ally improve the estimate and reduce the bias by averaging the frequency
count for the positive and negative values for the same absolute value for the
threshold.
This count for each threshold level can then be multiplied by the profit
value corresponding to the threshold level to obtain the raw profit function.
Given that this data is from a small sample set, we can expect this to be
noisy. Figure 8.2a is the plot of the probability estimates from a simple
count of the number of level crossings. The underlying spread series is a
white noise sample with 75 data points. Figure 8.2b is the plot of the profit
made for trading the spread at a particular threshold, which is equal to the
threshold value itself. Figure 8.2b is therefore a straight line with slope 1.
The raw profit profile is a product of the two values for a given threshold.
Figure 8.3 is a plot of the raw profit profile for the white noise sample
with 75 data points, as shown. One can see how noisy and jagged the curve
is. If the raw curve were to be used as is, it could be rather confusing to arrive
at any meaningful conclusion on where exactly the thresholds must be placed.
128
STATISTICAL ARBITRAGE PAIRS

Let us now attempt to explain the reason why we obtain such a noisy es-
timate for the profit profile. Note that we have a fine level of discretization
that is coupled with a small sample size. This has led to a step function form
for the count function, which in reality is expected to be monotonically de-
creasing. Also, notice that whenever we hit a step, the profit profile kinks
upward. We shall term this the discretization effect. To obtain a frequency
count that is monotonically decreasing, we would need to correct for this
discretization effect. We can correct for the discretization effect and ensure
a monotonically decreasing function by performing a simple linear interpo-
lation between the points constituting the two levels in the step function. To
show what we mean, look at Figure 8.4.
After this adjustment, even though the count is monotonically decreas-
ing, it is still not smooth. The solution we propose to overcome this is widely
Trading Design
129
FIGURE 8.2A
Probability Estimates from Counts.
Sigma Away from Mean
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
1.8
2.0
0.0
Probability
0.1
0.2
0.3
0.4
0.5
FIGURE 8.2B
Profits Levels.
Sigma Away from Mean
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
1.8
2.0
Profit
0.0
0.5
1.0
1.5
2.0

known as regularization. The following section contains an in-depth de-
scription of the regularization process. Upon completion of the regular-
ization process, the resulting count function may be used to calculate the
profit profile and the maximum value read off as the optimal threshold
value to use.
REGULARIZATION
Let us restate the problem for sake of clarity. We are attempting to estimate
the frequency function for level crossing given a sample realization. Such
problems involving the estimation of functions given data fall under the
general subject area of inverse problem theory. Regularization is one of the
most basic ideas of this theory. The fundamental idea in regularization is
that of two cost measures. The first cost measure quantifies the degree of
agreement of the computed function to the given data. The second cost
measure quantifies the deviation from a known property of the function like
130
STATISTICAL ARBITRAGE PAIRS
FIGURE 8.3
Profitability of Thresholds: No Inventory Constraints.
Amount of Sigma Away from Mean
0.00
0.2
0.4
0.6
0.8
1.0
1.2
1.4
1.6
1.8
2.0
Profit Profile
0.00
0.05
0.10
0.15
0.20

smoothness. In the process of evaluating the function given data, it is very
likely that the two cost measures are somewhat at odds with each other. If
we decide to fit the functional form very closely to the data, then we may
have to give some slack on the degree of smoothness of the data. However,
if we adhere strongly to the notion that the function is smooth, we may have
to sacrifice on the agreement of the function to the data. The choice of the
function therefore involves a delicate balancing act between the two cost
measures. Note that the previously mentioned idea can also be couched in
terms of the classic and ubiquitous notion in statistics of the compromise be-
tween goodness of fit and bias. If the reader is thinking that the idea has a
familiar ring to it, it is probably because we visited this notion before in
Chapter 2 (and you can be sure that you will read of this again in the book).
Depending on the nature of the second cost measure that relates to the
property of the function being estimated, regularization is referred to by
Trading Design
131
FIGURE 8.4
Raw Counts Adjusted for Monotonicity.
Amount of Sigma Away from Mean
0.00 0.15 0.30 0.45 0.60 0.75 0.90 1.05 1.20 1.35 1.50 1.65 1.80 1.92 2.10
0.0
0.2
0.1
0.3
0.4
0.5
Raw Counts
Monotonic Adjustment

many different names. Methods that use a log-like function for the cost
measure are popularly called maximum entropy methods, or MEM methods
for short. If the cost measure is the sum of the squared difference between
adjacent points in the estimated function, then it is called Tikhonov-Miller
regularization.
So, the question now turns to what kind of regularization we should use
in our case; that is, what property of the function should we try to capture
in the regularizing cost measure? In addition to being monotonically de-
creasing, the other property that we can expect from the function is that it
is smooth. We could therefore use the Tikhonov-Miller regularization to en-
sure smoothness of the resulting estimate. We now describe the Tikhonov-
Miller process.
We are given data points
. The xi
series in the data set refer to the threshold values, and the yi series are the
counts corresponding to them. If this data set is representative of the actual
function, then we should use the values of y as is in the final function. How-
ever, the data are from a single sample set and therefore contain the peculi-
arities unique to this sample, leading to a step function form for the counts.
We expect the curve to be a smooth monotonic decreasing function. As
mentioned earlier, we introduce a penalty term for the roughness of the
curve. This penalty term is the sum of squared differences between adjacent
points of the estimated function. The cost function to minimize is now a
weighted sum of the two cost measures as shown next.
Let z1,z2,z3, . . . ,zn represent the estimated function for the points
x1,x2,x3, . . . ,xn correspondingly. The cost function with the two terms is then
(8.1)
It is easy to recognize that the first part is a least-squared cost measure, and
the second part is the penalty for roughness of the curve. Note that this cost
measure is multiplied by a term l. This is the trade-off factor, and it a meas-
ure of how much of a fit error we are willing to allow for reducing the
smoothness cost by one unit. The problem of Tikhonov-Miller regulariza-
tion is to minimize this function with an appropriate value of l. Note that
the choice of l is crucial, as it determines the trade-off between smoothness
and fit error and, in turn, the final shape of the function. So, how do we de-
termine the correct value for l and the resulting regularized function? We
will describe the process by way of example.
Let us consider a simulated white noise sample that we generated. We
design the threshold values and do a basic count of the number of times the
−
(
)
+
−
(
)
+ … +
−
(
)




−
z
z
z
z
z
z
n
n
1
2
2
2
3
2
1
2
λ
cost =
−
(
)
+
−
(
)
+ … +
−
(
)
+
y
z
y
z
y
z
n
n
1
1
2
2
2
2
2
x
y
x
y
x
y
x
y
n
n
1
1
2
2
3
3
,
,
,
,
,
,
,
,
(
) (
) (
) … (
)
132
STATISTICAL ARBITRAGE PAIRS

spread exceeds the thresholds. The count is this example is represented as a
fraction, which is obtained by dividing it by the total number of sample
points. Then we construct the cost function corresponding to these counts.
Strictly speaking, a constrained minimization would need to be performed
on the cost function by anchoring the count fraction at zero to be at the
value 0.5. This is to recognize the assumption of symmetry of the spread
about its mean; that is, the total count fractions above and below the mean
are likely to be at 0.5. However, we will do just the unconstrained version
here.
The cost function just shown is then minimized using various values of
l to obtain estimates of the count fraction function. A plot of the fit error
against values of l in a log scale is shown in Figure 8.5. Note that the fit
error remains relatively constant, close to zero for small values of l. For
these small values of l, the fit error dominates the cost function. After a par-
ticular threshold value, further increases in l are accompanied by fit error in-
creases. Let us call this threshold value the heel of the curve. This is the point
after which the regularization cost measure takes control. Increases in l lead
Trading Design
133
FIGURE 8.5
Lamda Plot.
Log (λ)
–6
–4
–2
0
2
4
6
0
4
8
12
Cost

to a deterioration of fit in favor of increased smoothness. Then again, past
another value of l, the fit error becomes insensitive to the l value. At this
point the function is more or less a straight line at the mean of all the points
(since this is the line that would lead to the lowest cost for the smoothing
function.
Our choice for l is right at the heel of the curve. If we move l to the left
of the point, then the fit error dominates the cost function. Moving to the
right of the point results in the smoothing term dominating the cost func-
tion. Choosing the value of l to be at the heel of the curve achieves a fine
balance between the two cost measures and is the value that we choose.
The function values for this value of l are evaluated and plotted in Fig-
ure 8.6. The profit profile is then computed from the regularized curve and
is as shown in Figure 8.7. The maximum is now easily read off from this
graph and determines where we place the threshold for our trading signal.
The maximum occurs at 0.75 times the standard deviation, which is also the
theoretical value, thus validating our approach.
134
STATISTICAL ARBITRAGE PAIRS
FIGURE 8.6
Regularized Plot of Counts.
–0.2
0.3
0.8
1.3
1.8
0.2
0.3
0.4
0.5
0.1
0.0
Amount of Sigma Away from Mean
Count Adjusted for Monotonicity
Regularized Curve

TYING UP LOOSE ENDS
In this section we highlight some issues of importance that were not covered
in the earlier discussions.
Multiple Thresholds Design
As mentioned earlier, the need for multiple threshold design arises when the
spread is generated using a mixture density white noise process. We could do
this by segmenting the time series sample based on periods or time of day.
The thresholds are then estimated for each sample. Subsequently, they are
checked to see if the difference between the values corresponding to the data
sets is significant. If it is, then we have multiple thresholds. Otherwise, we
stick to the single threshold approach. Note that in the case of multiple
thresholds there are inventory limits to be decided at each level, and the
problem is far from being solved in a conclusive manner.
An approach to circumvent multiple threshold design is to do the
threshold estimation in a dynamic fashion. The levels to apply currently are
Trading Design
135
FIGURE 8.7
Profit Profile Estimation.
Amount of Sigma Away from Mean
0.00 0.15 0.30 0.45 0.60 0.75 0.90 1.05 1.20 1.35 1.50 1.65 1.80
2.10
1.95
Profit Profile
0.00
0.05
0.10
0.15
0.20
Regularized Profit Profile
Raw Profit Profile

determined based on the data in the immediate past. The process could be
repeated at regular time intervals and the spread levels determined on a con-
tinuous basis.
Sharpe Ratio Calculations
We will desist from calculating the Sharpe ratio for a single pair because the
portfolio of pairs traded determines in a great way the eventual Sharpe ratio.
Time-Based Stops
As noted in Chapter 6, the mere passage of time adds to the risk of holding
an unconverged spread. This is because of the residual common factor ex-
posure resulting in the phenomenon of mean drift. With the passage of time,
the SNR ratio deteriorates. We therefore need to calibrate the SNR ratio at
which we would end up unwinding the position regardless of convergence.
In some cases it may be worthwhile looking at unwinding at the mean
value or zero spread instead of waiting for the spread to swing to the oppo-
site direction.
SUMMARY
When trading the spread, it is desirable to trade at threshold levels that
yield the maximum profits.
A large threshold value trades infrequently for a large profit, and a small
threshold value trades frequently for a small profit.
The optimal value for the threshold is between the extremes.
Finding the optimal value for the threshold is easier done using non-
parametric methods rather than parametric methods.
The profit function to be maximized can be constructed from sample
data using a two-step process of ensuring monotonicity of the crossover
distribution followed by Tikhonov-Miller regularization.
The abcissa for the maximum value of the profit function is the desired
threshold value.
FURTHER READING MATERIAL
Hidden Markov Models
MacDonald, Iain L., W. Zuchinni and W. Zucchii. Hidden Markov and other Mod-
els for Discrete Valued Time Series. (Boca Raton, Florida: CRC Press, 1997).
Ergodic Theory
Walters, Peter. An Introduction to Ergodic Theory. (New York: Springer Verlag,
2000).
136
STATISTICAL ARBITRAGE PAIRS
