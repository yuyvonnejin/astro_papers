# Chapter 7: Testing for Tradability

**Part 2: Statistical Arbitrage Pairs**

*Pages 117-130*

---

104
INTRODUCTION
In Chapter 6 we discussed the process of choosing potential stock pairs. In
this chapter we will focus on whether the identified candidate pairs are ac-
tually tradable. Based on the discussions so far, we can state that a pair is
tradable if the stocks making up the pair are cointegrated. We need to bear
in mind, however, that in most cases we are dealing with systems that are not
exactly cointegrated. As a matter of fact, in the course of examining the can-
didate pairs, we can almost always expect to have a residual factor exposure
causing the phenomenon of mean drift, thereby resulting in the signal to be
nonstationary. However, if the signal-to-noise ratio is good enough, then for
all practical purposes we could treat the residual series as stationary for the
time period of the trade. Based on the preceding observations we could refine
the phrasing of our question as follows: How do we decide that a pair is
tradable even though it deviates from ideal conditions of cointegration? To
seek out an approach to answer that, we could draw on the insights gleaned
from cointegration testing procedures. With that in mind, let us outline the
process of verifying that two stocks are indeed cointegrated.
Most verification processes are based on the “If it walks like a duck and
quacks like a duck, it must be a duck” philosophy. Needless to add, the ap-
proach to cointegration testing is also along the same lines. We identify the
properties that must be satisfied if cointegration were indeed true and check
to see if the properties hold. If they do, then the stock pair in question is de-
clared cointegrated. Let us therefore review some properties of cointegrated
systems that could be potentially of use in the testing process.
We start off with the Stock-Watson characterization of cointegrated
systems. Each individual stock series is modeled as a sum of a trend compo-
nent and a stationary component. The property characteristic of cointe-
grated systems is that the trend components of the two stocks must be the
same. If the trend component is the same and the stationary component just
oscillates about some value, then there must be a strong correlation between
CHAPTER7
Testing For Tradability

1There is a one-step test for cointegration originally proposed by Johannsen, which
I do not discuss here. However, references for it are in the appendix.
the two stock series (not to be confused with the correlation between the
first differences or returns of the series). A strong correlation is usually evi-
denced by a good fit in the regression of one time series against the other.
Additionally, a good fit is characterized by a strong t statistic and r-squared
measure. Therefore, deducing from the preceding information, we could
look for a good value for the t statistic and the r-squared measure from the
regression of the two time series, infer a strong correlation between the two
series, and declare the existence of a common trend. This sounds logical,
does it not? However, it is not true. Let us see why that is.
Upon careful examination of the preceding argument, it can be seen that
it is actually incomplete. The argument would be complete if we could assert
that the good fit upon regression or strong correlation property is a trait ex-
clusive to cointegrated systems. Only if that were true could we conclude
that evidence of the property implies cointegration. Unfortunately for us, the
good fit on regression property is not exclusive to cointegrated systems. As
a matter of fact and rather surprisingly, completely independent random
walks when regressed against each other can also result in a high r-squared
measure. This rather counterintuitive phenomenon was reported in the find-
ings of a simulation experiment conducted by Granger and Newbold, who
aptly coined the phrase “spurious regression” to describe it. Thus, as evi-
denced by spurious regression, the strong correlation property is not exclu-
sive to cointegrated systems and therefore cannot be used as a definitive test
for cointegration.
We now turn to another property of cointegrated systems. This is the
existence of a linear combination of two time series that is stationary and
mean reverting. That property is in fact a defining property of cointegration
systems. We could therefore design a cointegration test based on the verifi-
cation of this property. Such a test for cointegration was first prescribed by
Engle and Granger. The rationale behind the test proceeds somewhat like
this: If two time series are cointegrated, then a simple regression of one time
series against the other should produce a good estimate of the linear rela-
tionship. Also, the spread series resulting from the linear relationship, that
is, the residual series from the regression, must be stationary. Therefore, to
test for cointegration all we need to do is estimate the linear relationship be-
tween the two series given using simple regression and test for stationarity of
the residuals. If the residuals form a stationary time series, then we have a
cointegrated pair. Thus, cointegration testing is a two-step process:1
1. Determination of the linear relationship.
2. Stationarity testing on the residuals.
Testing for Tradability
105

We now go back to our original question. Knowing that we are dealing
with systems that are not exactly cointegrated, how do we adapt the cointe-
gration test to test for tradability? With regard to the first step, there is not
much of a change because in any case we would want to know the linear re-
lationship between the two stocks. The difference, however, is in the second
step. Contrary to the strict requirement of stationarity of the residual series
for cointegration, the pair is deemed tradable as long as the residual exhibits
a sufficient degree of mean reversion. I will seek to quantify this idea of
mean reversion and show how the results may be used to directly verify
whether a stock pair is tradable or not. Thus, similar to the cointegration
testing, testing for tradability is also a two-step process: estimation of the lin-
ear relationship and measuring the degree of mean reversion. We will discuss
these two steps in detail in the following section, on the linear relationship.
Let us start with the estimation of the linear relationship.
THE LINEAR RELATIONSHIP
The linear relationship between the two time series is given as
(7.1)
In Equation 7.1, the left-hand side of the equation represents a linear com-
bination of the two time series; g in the equation is the cointegration coeffi-
cient. The right-hand side of the equation therefore represents the residual
series and is expressed as the sum of two components: m is the equilibrium
value, and et is a time series with zero mean, which may be construed as the
disturbance term in the equilibrium. If the series were mean reverting, then
we would expect its value to oscillate about the equilibrium value. Owing to
this, the linear relationship between the two series is also termed the equi-
librium relationship, characterized by the two values g and m. It is therefore
important to remind ourselves of the economic interpretation of these two
values.
The interpretation of g as the common factor beta between the two
stocks was already discussed in Chapter 6. We are now left with the inter-
pretation of m. To do that, let us consider a portfolio long one share of stock
A and short g shares of stock B. The g shares of B represents a position in
terms of stock B that is equivalent to one share of A. Now, according to the
equilibrium relationship, such a portfolio yields an average cash flow of m,
which is given back when the position is reversed. Thus m represents the pre-
mium paid for holding stock A over an equivalent position of stock B. But
log
log
p
p
t
A
t
B
t
(
) −
(
) =
+
γ
µ
ε
106
STATISTICAL ARBITRAGE PAIRS

do such premiums exist in real life? As a matter of fact, stocks do trade at a
premium for a variety of reasons. Greater relative liquidity (liquidity pre-
mium), the possibility of the firm being a takeover target (takeover pre-
mium), and pure charisma on the part of some stocks are some reasons that
come to mind. Therefore, in the evaluation of the equilibrium relationship
care must be taken to estimate both the values g the cointegration coefficient
and m the premium.
We will discuss two approaches to estimating the equilibrium relation-
ship. The first approach is based on the multifactor framework. The second
approach is the regression approach. Let us begin with the multifactor
approach.
ESTIMATING THE LINEAR RELATIONSHIP:
THE MULTIFACTOR APPROACH
In Chapter 6 we mentioned that the cointegration coefficient could be esti-
mated by performing a regression of the common factor returns of one stock
against the other. The estimated value from the regression is the cointegra-
tion coefficient. Also, the formula for the regression coefficient can be ex-
pressed in terms of the covariance and variance of the stocks involved. Now,
exploiting the multifactor framework the variance and covariance may be
expressed in terms of the factor exposures and the factor covariance matrix.
Thus, the regression formula may be expressed completely in terms of the
constructs of the multifactor framework and may be used to evaluate the
cointegration coefficient.
It is important to note here that we have two values for the cointegra-
tion coefficient depending on the choice of the independent variable. If the
linear relationship is expressed assuming stock B to be the independent vari-
able, we have
(7.2)
(7.3)
Alternately, if the equilibrium relationship is represented assuming stock A
to be the independent variable, we have
(7.4)
res
p
p
t
t
B
t
A
=
(
) −
(
)
log
log
′
,
γ
γ
β
=
=
(
)
( )
=
AB
A
B
B
A
T
B
B
T
B
r
r
r
e Fe
e Fe
cov
,
var
res
p
p
t
t
A
t
B
=
(
) −
(
)
log
log
γ
Testing for Tradability
107

(7.5)
We now have two relationships and two values for the cointegration coeffi-
cient, bringing us to the question of which value to use in our tests. We sug-
gest going with the larger of the two. From a purely numerical viewpoint in
terms of reducing precision errors, we are better off estimating the larger of
the two numbers. This choice has some additional implications. To see that,
let us suppose that our choice was g (stock B is the independent variable) be-
cause g > g′, then it follows from the formulas that
. Thus,
by choosing the larger of the two values for the cointegration coefficient, we
are by implication designating the stock with lower volatility as the inde-
pendent variable.
Once the value of the cointegration coefficient is determined, we can
very easily evaluate the residual time series. From the earlier discussion on
the linear relationship, the equilibrium value m is the mean value of the
residual time series. If this is significantly different from zero, we have a
nonzero equilibrium value. Otherwise, we could assume that it is zero. To
summarize, the steps involved in estimating the equilibrium relationship are
as follows:
1. Calculate the two values g and g′ using multifactor model constructs.
2. Determine which value must be used for the cointegration coefficient.
Our choice is guided by the larger of the two values g and g′.
3. Construct the time series corresponding to the appropriate linear com-
bination and evaluate its mean. If it is significant, we have a nonzero
equilibrium value; otherwise, it is zero.
ESTIMATING THE LINEAR RELATIONSHIP:
THE REGRESSION APPROACH
The linear relationship may also be estimated using a regression approach.
The use of regression to estimate the linear relationship is based on the
premise that if two series are cointegrated, then a simple regression of one
time series against the other should give us the cointegration coefficient and
the value of the premium. The slope of the regression line is the cointegra-
tion coefficient, and the intercept is the premium.
The attractiveness of the regression approach is that the general method-
ology of regression is well known and has found ready application in innu-
merable situations. Implementations of the ordinary least squares approach
is part of most software packages and may be readily used on the prepared
var
var
r
r
B
A
( ) <
( )
γ
βBA
A
B
A
B
T
A
A
T
A
r
r
r
e Fe
e Fe
=
=
(
)
( )
=
′
cov
,
var
108
STATISTICAL ARBITRAGE PAIRS

data set. In fact, it has often been argued that the simplicity of the regression
process is probably its most powerful feature. Then why do we even attempt
to discuss it at length? Well, it is also true that although the general idea of
regression is relatively simple, the simplicity of the process lends itself to
hasty application without much thought. Thus, ironically, the pervasiveness
and simplicity of the regression approach is the reason to discuss aspects of
the regression approach in some detail.
Proper use of regression is possible only if we thoroughly understand the
standard regression scenario and the deviations of our situation from the
standard. Let us therefore examine the standard regression scenario as ap-
plied to physical systems. Central to physical systems is the study of cause
and effect; that is, the response of the system to a particular stimulus. If the
expectation is that the response is proportional to the stimulus, the process
of linear regression comes in very handy in measuring this constant of pro-
portionality. The typical experiment involves subjecting the system to a se-
ries of inputs or a stimulus in a specified range and measuring the response
of the system to those inputs. The input–output pairs then form the data set
on which the regression is run. The independent variable in this case is the
input or stimulus, and the slope of the regression is the constant of propor-
tionality connecting the stimulus to the response.
Let us now highlight some aspects of the experimental process. Note
that in this case, since the experimenter is the one administering the stimu-
lus to the system, he or she can design it to be accurate with a very small
magnitude of error. We can therefore assume that there is no error in the
input data. However, the output data come from the response of the system
and may not be known accurately due to imperfect experimental conditions.
Also, if the experimental conditions do not change dramatically during the
course of the trials, we may assume that the error manifest in each observa-
tion of the response is drawn from a common probability distribution. Thus,
here is a situation where the input is known relatively accurately, and the
source of error is only in the output with an error standard deviation that is
constant across all observations.
Now let us see how stock price data relates to the scenario described
above. First, it may be argued that the price of a stock is known exactly.
Then where is the source of error? Note that we use just one representative
value for the price in a given time period, while in actuality the price changes
constantly within the period itself. Therefore, a reasonable case may be
made for the existence of uncertainty or error associated with our choice for
the price in the time period. Next, in our situation, there is no distinct sep-
aration of cause and effect. The prices of the two stocks may very well be
feeding off each other, as discussed in the error correction model for cointe-
gration in Chapter 5. Since it is not possible to easily separate cause from ef-
fect in this scenario, and both of the price values are read as outputs, we are
Testing for Tradability
109

now faced with a situation where there could be uncertainty or error in
both variables. This is vastly different from the standard linear regression
case, which assumes errors only in one variable.
Also mentioned earlier, each stock moves constantly, reaching its own
highs and lows within a time period, with the high and low price character-
izing the range of price movement. Although we allow ourselves to choose
only one representative price for a given time period for each stock within
this range, we also admit that there is a certain amount of uncertainty asso-
ciated with our choice. But data points in each time period are chosen from
the price ranges of different magnitudes. Under such circumstances, it would
be rather facetious to assume a constant probability distribution for the un-
certainty or errors that are intricately linked to the magnitude of the price
range in a given period. We can strongly assert that our situation is one
where the uncertainty associated with each data point is different. This is
also different from the standard regression scenario of constant variance in
the observations.
Therefore, to sum up, we have a situation where there is error associated
with both observations, and the variance of the observation error is also a
varying quantity. Although the differences of our situation with the standard
regression scenario are substantial, they are by no means novel. Such situa-
tions have been encountered in a variety of other applications and may be
applied to ours without change. Going that route, however, adds to the com-
plexity of the process. We will briefly discuss the solution approach in this
case to highlight the issues and proceed to suggest a much simpler approach.
The situation of nonconstant error distributions coupled with errors in
both variables can be handled by minimizing the chi-squared merit function,
given as
(7.6)
In Equation 7.6,
are the variances of the error in the
observations
. The errors are assumed to have a zero
mean and may be calibrated based on the range of movement of the stock
within each time period. Note that for our purposes it is not important to
have an absolute measure of the variance of the errors, just that the values
be proportional to the actual variances.
To further understand how the chi-squared function handles the situa-
tion of nonconstant error distributions, let us examine it in a little bit of de-
tail. The value in the numerator of the merit function is the squared error in
the regression. If the variance as shown in the denominator was a constant,
then the minimization boils down to minimizing the sum of squared errors,
log
log
p
p
t
A
t
B
(
)
(
)
 and
var
var
ε
ε
t
A
t
B
(
)
( )
 and
χ
γ µ
γ
µ
ε
γ
ε
2
2
2
1
,
[log
log
]
var
var
(
) =
(
) −
(
) −
(
) +
( )
=∑
p
p
t
A
t
B
t
A
t
B
t
N
110
STATISTICAL ARBITRAGE PAIRS

which is the ordinary least squares procedure. The denominator term, in
fact, weights each data point in the cost function to be inversely propor-
tional to the variance of the individual error terms. Thus, it may also be
thought of as the sum of squared errors each normalized by its variance.
This approach to regression using the chi-squared merit function is some-
times also called the weighted least squares approach.
However, typical applications adopting a weighted least squares ap-
proach assume the error only in the response variable and not in both.
Specifically, those applications do not have the term with g 2 in the denomi-
nator. The presence of this term in the denominator complicates the mini-
mization of the chi-squared function, in that the derivative of the
chi-squared function with respect to g is now nonlinear, and so we may need
to resort to numerical methods to solve this. In summary, the regression
process can get fairly involved if we are to account for the varying error
probability distributions in the measurement with errors in measurement for
both the variables.
Nevertheless, if there is a way to construct a price series such that the er-
rors associated with the observation in each time period may be assumed to
be the same, then we can do away with these complications, work with just
ordinary least squares, and arrive at a reasonable answer. Let us see if we
might be able to do that.
Note that in the previous paragraph we mentioned that we choose only
one representative price for a given time period from the range of stock
price movement for that period. In a typical scenario where the length of a
period is one trading day, the standard convention in the construction of
daily time series is to use the closing price at the end of the trading day; that
is, the latest price in the process of serial price adjustment. Let us call this
method for recording the price time series the close-close method. Time se-
ries of this type are usually constructed to perform a mark to market of stock
inventory. Given the nature of the auction process and the price discovery
mechanism, this is definitely a reasonable choice. But is this approach to
data construction appropriate for our purposes? It is seductive by habit to
use the same construction regardless of purpose even though such an exer-
cise may be ill-advised. Care must be taken to ensure that the process of data
construction is a reflection of the specific purpose at hand.
Our purpose is to examine the price relationship between two stocks. In
this quest, to examine price relationships, more important than the closing
price in a given time period is the answer to the question, “At what price in
the time period was the liquidity a maximum?” That would be the consen-
sus price in the time chunk at which the most buyers and sellers agreed that
the price was right and a lot of shares changed hands. Therefore, conclusions
drawn on the maximum liquidity price series of two stocks would be more
reliable than using the close-close approach. A reasonable proxy for the
Testing for Tradability
111

maximum liquidity price is the volume weighted average price, commonly
termed as the VWAP price. We could therefore construct our time series
with VWAP prices.
By choosing the VWAP price we are arguably within reason to assume
that the error distributions of the VWAP price from the maximum liquidity
price is about the same regardless of the magnitude of the price range. We
can therefore resort to the simple ordinary least squares version in our re-
gression analysis. Of course, the manner in which the calculation of standard
error forming the basis for the t statistics tests would still need alteration. In
our scenario of cointegration or tradability testing, the emphasis on the t sta-
tistic is rather low, and therefore we contend that this is something we can
live with. Additionally, note that using the VWAP price has the tendency to
temper extreme values and therefore has the added benefit of minimizing
the effect of outliers on the regressions. In conclusion, the time series con-
structed with the VWAP price is better suited to understand equilibrium re-
lationships and should be the preferred approach.
However, this does not do away with the need to decide which of the
two price series we should use for the independent variable. We will avoid
being repetitive and just say that the same idea as was adopted in the multi-
factor model case may be applied here, also.
TESTING RESIDUAL FOR TRADABILITY
Subsequent to estimating the equilibrium relationship we need to construct
the residual time series. Although we advocated using VWAP prices to esti-
mate the equilibrium relationship, we recommend constructing the residual
time series by applying the equilibrium relationship to the time series of
stocks constructed using the close-close method. If the two series are indeed
cointegrated, constructing such a time series provides us with a fairly good
picture of the oscillations about the equilibrium value.
We begin by reviewing the ideal situation. In an ideal situation for trad-
ability, the two stocks would be cointegrated, and the residual series would
be stationary. It is therefore desirable that the properties of the residual se-
ries exhibit the characteristics of stationary series. One of the properties of
stationary series, the property of mean reversion, is of particular importance
to us. This is relevant because pairs trading is a bet that the residual series
will revert to its mean or equilibrium value. In other words, deviations from
the mean are quickly corrected by the series moving back toward the mean.
It would therefore be nice if we could quantify the degree of mean reversion
of a given time series.
It turns out that highly mean-reverting series are also characterized by a
high frequency of zero-crossings. A zero-crossing is defined as the transition
of the time series across its long-run mean. The frequency of zero-crossing is
112
STATISTICAL ARBITRAGE PAIRS

then the number of times we can expect the time series to cross its equilib-
rium value in unit time. Thus, the zero-crossing frequency provides us with
a quantitative characterization for the mean reversion property.
Notice that if the zero-crossing rate is very high, then the time to revert
to mean is short, implying that the time we need to hold the paired position
is small. The signal-to-noise ratio is bound to be good, and we could be
more comfortable with the idea that the pair is tradable. Thus, a high zero-
crossing rate for the residual series is a preferred trait and directly appeals to
our requirements.
A high zero-crossing rate is also indicative of a stationary series. To
strengthen this conviction, we make an observation in contrast by consider-
ing the example of Brownian motion a nonstationary series. Even though the
distribution of Brownian motion is symmetric about the mean, the zero-
crossing event is very infrequent. The theoretical explanation for the phe-
nomenon is well captured by the famous arcsine law for Brownian motion
discovered by P. Levy. The law provides us with information on the last pas-
sage time, or the last time that the Brownian motion visited zero. More pre-
cisely, let us consider a Brownian motion starting at zero, or time t = 0 and
stopped at time T. If g is the last time when zero is visited, then the proba-
bility distribution satisfies
(7.7)
The density function corresponding to this is given as
(7.8)
A quick plot of the density graph in Figure 7.1 shows that we expect the zero
crossing to have occurred with high probability only at the extremes of the
time interval. Thus, we would expect very few zero crossings for Brownian
motion a nonstationary time series.
For a stationary ARMA time series with known parameters, the theo-
retical zero-crossing rate may be calculated using the formula developed by
Rice. The Rice formula is the sum of a series of zero-crossing probabilities
at various time steps. The probability at each lag is calculated using the auto-
correlation function. Thus, if the residual series is stationary and the ARMA
parameters are known, we can apply Rice’s formula to obtain the zero-
crossing rate. Note that this requires us to estimate the ARMA parameters
with the assumption that the series is actually stationary. This is something
we wish to avoid. We favor a model free approach and will focus on that to
obtain an estimate of the zero-crossing rate. Therefore, even though it would
P u
u T
u
( ) =
−
(
)
1
1
π
P g
u
u
T
<
(
) = 2
π arcsin
Testing for Tradability
113

be a worthwhile endeavor, we do not discuss Rice’s formula in detail. Inter-
ested readers can find more specifics on this in the references at the end of
the chapter.
As mentioned earlier, our focus remains on the estimation of the zero
crossing rate directly from the given data sample. Obviously, the most direct
approach would be to count the number of zero crossings of the residual se-
ries and calculate the zero-crossing rate by dividing the number of crossings
by the total time. However, given that we are doing this with a sample size
of 1, the result is likely to be strongly biased to the residual series at hand.
The dilemma facing us is that we have only one realization of the residual se-
ries. The general idea of averaging across many sample residual series to rid
ourselves of the bias is not possible.
To resolve this, we resort to a resampling technique popularly known as
the bootstrap. In the bootstrap, however, we look to estimate the distribu-
tion of the time between two crossings; that  is, the reciprocal of the cross-
ing rate. Note that the time between zero crossings is directly related to the
time that we expect to hold the paired position. Thus, the test for tradabil-
ity also leads us to an estimate of the holding period, which can be used as a
benchmark for time-based stops. The time between two crossings relates di-
rectly to the trading horizon and is therefore of direct relevance for trading.
114
STATISTICAL ARBITRAGE PAIRS
FIGURE 7.1
Density Plot of ArcSin Distribution.
0
20
40
60
80
100
Time Steps
0.010
0.015
0.020
0.025
0.030
Density

The process works as follows:
1. First, we get the sample small size population of time between crossings
by counting the time between subsequent crossings in the residual series.
2. A probability distribution is then constructed by resampling repeatedly
from the existing sample. The large sample obtained as a result of the re-
sampling exercise is then used to construct the probability distribution.
3. Percentile levels may then be constructed for the population. We can
then check to see if the rates at the desired percentile levels on either side
of the median satisfy our trading requirements. If they do, then we de-
clare the pair tradable and vice versa.
Example
We now illustrate with an example the application of the process just de-
scribed. For illustrative purposes, we carefully picked two stocks from the
semiconductor sector and sampled their prices as of the day’s close for 90
days. Although we advocate the use of VWAP prices to do the regression, for
sake of expediency we ran an ordinary least squares method on it two times,
changing the independent variable. Results from the regression for the larger
of the two g values are as follows:
Equilibrium value
m = –0.6971
Cointegration coefficient
g = 1.0617
R-squared from the regression is 0.7965
Figure 7.2a is a scatter plot of the log-price series of the two stocks against
each other. Figure 7.2b is the residual time series. A cursory look at the
Testing for Tradability
115
FIGURE 7.2A
Scatter Plot.
Log (Stock A)
1.4
1.5
1.6
1.7
1.8
2.1
2.4
Log ( Stock B)

residual time series seems to suggest that it is indeed tradable. We now run
the bootstrap procedure on it and obtain the population. A quick look sug-
gests that in the extreme the time between zero crossings can be as long as
14 to 26 days with a median value of about 5 days. The pair definitely
seems to be in tradable category. However, it might be better to liquidate the
position on reversion to zero instead of waiting for an excursion of magni-
tude in the other direction.
SUMMARY
Tradability testing is a two-step process consisting of evaluating the lin-
ear relationship and measuring the degree of mean reversion of the
residual.
The linear relationship between the log-price series of the two stocks is
characterized by the cointegration coefficient and the stock premium.
They may be estimated in a multifactor framework or by ordinary least
squares regression.
The spread series can be calculated by applying the linear relationship.
The degree of mean reversion of a series is quantifiable in terms of the
zero-crossing frequency.
The zero-crossing frequency can be directly estimated using the boot-
strap procedure.
The reciprocal of the zero-crossing frequency is indicative of the trading
period, and a pair may be deemed tradable if we are satisfied with the
range of trade periods or zero crossing frequencies generated by the
bootstrap.
116
STATISTICAL ARBITRAGE PAIRS
FIGURE 7.2B
Residual Time Series.
Time
0
20
40
60
80
0.2
Residual
0.1
0.0
–0.1

FURTHER READING MATERIAL
Arcsine Law and Zero Crossing
Levy, P. Processus Stochastiques et Mouvement Brownien. Paris: Editions Jaques
Gaby, 1948.
Rice, S. O. “Mathematical Analysis of Random Noise.” Bell System Technical Jour-
nal 24 (1945): 46–156.
Linear Regression
Press, W. H., and others. Numerical Recipes in C, (Cambridge, UK: 2nd Edition.
Cambridge University Press, 1992): 656–670.
Spurious Regression
Granger, C. W. J. and P. Newbold “Spurious Regression in Econometrics,” Journal
of Econometrics 2 (1974): 111–120.
Philips, P. C. B. “Understanding Spurious Regression in Econometrics,” Journal of
Econometrics 33 (1986): 311–340.
Resampling Methods and BootStrapping
Good, Philip I. Resampling Methods, A Practical Guide To Data Analysis. (Cam-
bridge, Mass.: Birkhauser Boston, 1999).
Testing for Tradability
117
