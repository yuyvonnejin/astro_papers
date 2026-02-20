# Chapter 6: Pairs Selection in Equity Markets

**Part 2: Statistical Arbitrage Pairs**

*Pages 98-116*

---

85
INTRODUCTION
In Chapter 5, we explained that strategy design was essentially a three-step
process. The three steps are identification of stock pairs, cointegration test-
ing, and trading rule formulation. In this chapter, we focus on the first of the
three steps, the process of identifying potential stock pairs. In this step we es-
sentially short-list the pairs for cointegration testing and further analysis.
Why do we need to do that? We could just as well work with a candidate list
of all possible pairs, run cointegration tests on all of them, and eliminate
pairs that fail the tests. This certainly seems reasonable, except for the fact
that in a universe of 5,000 stocks, we have a total of about 12 million pairs.
CHAPTER6
Pairs Selection in
Equity Markets

Running tests on 12 million pairs is definitely not a viable option. Therefore,
the natural inclination is to try to reduce the number.
The most expedient way (not necessarily the best) to accomplish that is
by using heuristics, or rules of thumb. In the heuristics approach, the list of
pairs is explicitly partitioned into two sets: potentially cointegrated and not
potentially cointegrated. This partitioning is accomplished by applying a set
of rules. The rules are designed to exclude pairs with a slim chance of being
cointegrated. This limits the number of pairs in the candidate list and re-
duces the number of cointegration tests that need to be performed. Al-
though this approach seems reasonable, it is best characterized as being ad
hoc. Different people have different belief systems about the market. There-
fore, reasonable people can come up with dramatically different rule sets
based on their personal experiences. This makes the rule sets anecdotal in
nature. Furthermore, it is possible for individuals to hold opposing views.
An aggregation of rules representing the beliefs of multiple individuals may
end up being inconsistent. This is now a case where the whole is lesser than
the sum of its parts and results in missed opportunities. It might therefore
be useful to put some thought into this to come up with a more definitive
methodology.
The methodology we prescribe here is distinctly different from the rules
of thumb or heuristics approach. Instead of attempting to evaluate explicit
partitions, this approach aims to arrive at a relative ordering of the pairs
based on the degree of comovement. Each pair is associated with a score/
distance measure. The higher the score, the greater the degree of comove-
ment, and vice versa. Notably, such a structure lends itself to deductive rea-
soning. If we find that a pair is unsuitable for pairs trading, then we have
good reason to believe that every pair with a score/distance measure worse
than the current pair is also unsuitable. The pair selection process now be-
comes equivalent to choosing a suitable threshold value for the distance
measure. Notice that this approach relies solely on the distance measure for
ordering the pairs. Therefore, a proper choice of the distance measure is key
to the pairs selection process.
Let us quickly examine the properties that would be desirable of the
score/distance measure. First, if the evaluation of the score/distance measure
took as much effort as cointegration testing, then it would defeat the pur-
pose. We may as well test for cointegration directly with all the pairs in the
exhaustive list. Therefore, at the very least, the evaluation of the distance
measure must be relatively easy and straightforward. Additionally, it is de-
sirable that the distance measure not be completely empirical. Empirical de-
ductions rely solely on historical data. This comes with an underlying
assumption that the fundamentals of the firm are essentially static. There are
no changes that impact the valuation of the firm. Needless to say, this need
not be true. Ideally, we would prefer to tie the evaluation of the distance
86
STATISTICAL ARBITRAGE PAIRS

measure to the fundamentals of the firm. Accomplishing this would help
provide a theoretical justification for the use of the score/distance measure
and therefore a sound economic rationale for our expectation of cointe-
grated behavior.
In this chapter, we focus on defining, justifying, and interpreting the
score/distance measure. It is therefore a bit theoretical in nature. To help mo-
tivate the choice of the score/distance measure, the nexus between cointe-
gration and arbitrage pricing theory (APT) is explored. We draw parallels
between the common trends model for cointegration and the ideas of APT.
Conditions to be satisfied for cointegration in the common trends model are
translated into APT constructs. This makes it possible to evaluate the
score/distance measure in the APT framework. Moreover, if the multifactor
implementation of APT is composed of fundamental variables, then the dis-
tance measure calculated relates to the fundamentals of the firm. We will
then have an easy evaluation procedure for the distance measure that is
firmly based on the fundamentals of the firm, thus satisfying the require-
ments of the score/distance measure.
In addition, we bridge the gap between theoretical expectations and
practical observations. Assumptions, caveats, and loopholes that are en-
countered in the process are stated explicitly. Insights gained in the exercise
will help us understand what can go wrong and the things to beware of
while trading. Sources of risk are identified and quantified with a view to en-
hance the understanding of the dynamics involved in pairs trading and the
kinds of pairs to avoid. Let us start with the common trends model.
COMMON TRENDS COINTEGRATION MODEL
Let us recall the common trends model from Chapter 5. We are given two
series yt and zt, as shown in Equation 6.1.
(6.1)
represent the so-called common trends or random walk compo-
nents of the two time series;
are the stationary and specific compo-
nents of the time series. If the two series are cointegrated, then their common
trends must be identical up to a scalar,
(6.2)
where g is the cointegration coefficient. Let us examine some of the implica-
tions of the common trends model.
n
n
y
z
t
t
= γ
ε
ε
y
z
t
t
,
n
n
y
z
t
t
 and
y
n
z
n
t
y
y
t
z
z
t
t
t
t
=
+
=
+
ε
ε
Pairs Selection in Equity Markets
87

Inference 1: In a cointegrated system with two time series, the innovations
sequences derived from the common trend components must be perfectly
correlated. (Correlation value must be +1 or –1).
Let us denote the innovation sequences derived from the common trends of
the two series as
. Recall from Chapter 2 that the innovation se-
quence for a random walk is obtained by differencing it. The innovation se-
quences shown here are therefore the result of differencing nyt and nzt,
respectively. In equation form, we have
(6.3)
According to the common trends model, the common trends must be iden-
tical up to a scalar.
(6.4)
Now, if we require
(6.5)
it follows from simple algebra on Equations 6.4 and 6.5 that
(6.6)
This means that the innovations derived from the common trends must also
be identical up to a scalar. Incidentally, the scalar also happens to be the
cointegration coefficient g. Now, if two variables are identical up to a scalar
(in this case the cointegration coefficient), they must be perfectly correlated.
If the cointegration coefficient is positive, then the correlation value is +1. If
it is negative, then the correlation value is –1.
Thus, in a cointegrated system the innovation sequences derived from
the common trends must be perfectly correlated.
Inference 2: The cointegration coefficient may be obtained by a regression
of the innovation sequences of the common trends against each other.
Based on the preceding discussion we have a linear relationship between the
innovation sequences given as
(6.7)
r
r
y
z
t
t
= γ
r
r
y
z
t
t
+
+
=
1
1
γ
n
n
y
z
t
t
+
+
=
1
1
γ
n
n
y
z
t
t
= γ
n
n
r
n
n
r
y
y
y
z
z
z
t
t
t
t
t
t
+
+
+
+
−
=
−
=
1
1
1
1
r
r
y
z
t
t
 and
88
STATISTICAL ARBITRAGE PAIRS

It therefore follows that the cointegration coefficient may be obtained by
performing a simple regression of one innovation sequence against the other.
The cointegration coefficient is therefore given as
(6.8)
Discussion
In this section we looked at conditions necessary for cointegration. We es-
tablished that the innovation sequences derived from the common trend
terms must be perfectly correlated. We urge the reader to take special note
of this fact. The idea resonates throughout the chapter and forms the basis
for the scoring function.
A subtle point to highlight at this juncture is that there are in effect two
correlation measures. One correlation measure pertains to the innovation se-
quences of the common trend alone. This correlation value is either +1 or –1.
Another correlation may be calculated on the innovation sequences of the
whole series, taking into account both the common trend and the stationary
components. This measure can take on a whole range of values depending
on the variance of the stationary components. The two correlation measures
are very different, and it important not to confuse one for the other.
Our next point pertains to the stationarity of the common trend and
specific components of the two time series. As far as common trends go,
there is no restriction on them. They can be stationary or nonstationary, and
this is neither critical nor material for cointegration. The same cannot be
said for the specific components. The definition of the common trends model
relies on their being stationary time series. Therefore, for cointegration
to exist, it is absolutely necessary for the specific components to be station-
ary. By implication, the first difference of the specific component must not
be white noise, because if the differenced series were white noise, then the
specific series would be a random walk, a nonstationary series. This violates
the stationarity condition for the specific component. Therefore, the first dif-
ference of the specific component cannot be white noise.
In summary, there are two conditions that need to be satisfied for coin-
tegration in a common trends model. First, the innovation sequences de-
rived from the common trends of the two series must be identical up to a
scalar. Next, the specific components of the two series must be stationary.
Having now established an understanding of the common trends model,
we turn to the issue of applying this to stock data. Application is possible
only if we separate the time series into nonstationary/common trends and
stationary/specific components. To do that, we look to arbitrage pricing
γ =
(
)
( )
cov
,
var
r
r
r
y
z
z
Pairs Selection in Equity Markets
89

theory (APT) and establish a link between APT and the common trends
model. This will be the focus of the discussion in the following section, on
common trends.
COMMON TRENDS MODEL AND APT
Earlier, in Chapter 2, the logarithm of stock price was modeled as a random
walk. To accommodate the common trends model, let us modify that a lit-
tle and consider the logarithm of the stock price to be a sum of a random
walk and a stationary series
log(pricet) = nt + et
(6.9)
where nt is the random walk, and et is the stationary component. Differenc-
ing the logarithm of stock price yields the sequence of returns. Therefore,
based on Equation 6.9, the return rt at time t may also be separated into two
parts
log(pricet) – log(pricet–1) = nt – nt–1 + (et – et–1)
(6.10)
(6.11)
where
is the return due to the nonstationary trend component, and
is
the return due to the stationary component.
Notice that the return due to trend component is the same as the inno-
vation derived from the trend component. Therefore, the cointegration cri-
terion pertaining to the innovations of the common trend may be rephrased
as follows: If two stocks are cointegrated, the returns from their common
trends must be identical up to a scalar. But why in the world should stocks
ever have common returns? Is there a financial rationale for these to exist
among stocks? The answer to that is a resounding yes, and APT comes in
handy in providing a comprehensive explanation for this. Recalling the ear-
lier discussions on APT, stock returns may be separated into common factor
returns (returns based on the exposure of stocks to different risk factors) and
specific returns (returns specific to the stock). If two stocks share the same
risk factor exposure profile, then the common factor returns for both the
stocks must be the same. This provides us with a rationale for when we
might expect stocks to have a common return component.
We are now ready to draw parallels between the common trends model
and APT. According to APT, stock returns for a time period may be sepa-
rated into two types: common factor returns and specific returns. Let these
correspond to the common trend innovation and the first difference of the
rt
s
rt
c
r
r
r
t
t
c
t
s
=
+
90
STATISTICAL ARBITRAGE PAIRS

specific component in the common trends model. For the correspondence
to be valid, the integration of the specific returns must be a stationary time
series.
Alternately, as discussed in the previous section, the specific returns
must not be white noise. But APT is a single time frame model and cannot
provide us with any guarantees on the time series of specific returns.
We would therefore have to make that leap of faith and assume that the
specific return series is not white noise. Nevertheless, it is reassuring to
know that the validity of this assumption is tested when running the coin-
tegration tests and pairs where the specific component is nonstationary are
eliminated.
Let us go ahead and make the assumption that the specific return is not
white noise. We can now interpret the inferences from the common trends
model in APT terms. The correlation of the innovation sequence is the com-
mon factor correlation. Also, the cointegration coefficient may be calcu-
lated using APT constructs to evaluate the common factor variance and
covariance in its formula. Let us now formally put all of the preceding dis-
cussions into an observation.
Observation 1: A pair of stocks with the same risk factor exposure profile
satisfies the necessary conditions for cointegration.
Condition 1
Now let us consider two stocks A and B with risk factor exposure vectors gx
and x, respectively. The factor exposure vectors in this case are identical up
to a scalar. We denote the factor exposures as
Stock A:
gx = (gx1,gx2,gx3,...,gxn)
Stock B:
x = (x1,x2,x3,...,xn)
Geometrically, it may be interpreted that the factor exposure vectors of the
two stocks point in the same direction; that  is, the angle between them is
zero.
If b = (b1,b2,b3,...,bn) is the factor returns vector, and
are
the specific returns for stocks A and B, then the returns for the stocks rA and
rB are given as
r
x b
x b
x b
b
r
r
x b
x b
x b
x b
r
A
n
A
B
n
n
B
=
+
+
+ … +
(
) +
=
+
+
+ … +
(
) +
γ
1 1
2
2
3 3
1 1
2
2
3 3
,
,
,
,
spec
spec
r
r
A
B
spec
spec
 and
Pairs Selection in Equity Markets
91

The common factor returns for the stocks are therefore
Thus,
. The innovation sequences of the common trend are identi-
cal up to a scalar. This satisfies the first condition for cointegration as per
the common trends model.
Condition 2
Now consider the linear combination of the returns.
The left-hand side of the equation represents the return of a portfolio long
one share of A and short g shares of B. The right-hand side shows that this
return is separable into common factor returns and specific returns of the
portfolio. Therefore
where
Notice that if the stocks A and B are cointegrated, then the common factor
return
becomes zero.
Additionally, the return on the long–short portfolio may also be viewed
as the output from differencing the spread time series. Based on the separation
of the return series, the spread series may also be represented as the sum of
two components. One is the integrated common factor return, which we shall
call the common factor spread. The other is the integrated specific return,
which we shall call the specific spread. Writing this in equation form, we have
spread
spread
r
spread
spread
r
spread
spread
spread
t
cf
t
cf
cf
t
t
t
t
cf
t
−
=
−
=
=
+
−
−
1
1
port
spec
spec
port
spec
port
spec
rcf
port
r
r
r
r
r
r
cf
A
cf
B
cf
A
B
port
port
spec
spec
spec
=
−
=
−
γ
γ
r
r
r
cf
port
port
port
spec
=
+
r
r
r
r
r
r
A
B
A
cf
B
cf
A
B
−
=
−
(
) +
−
(
)
γ
γ
γ
spec
spec
r
r
A
cf
B
cf
= γ
r
x b
x b
x b
x b
r
x b
x b
x b
x b
A
cf
n
n
B
cf
n
n
=
+
+
+ … +
(
)
=
+
+
+ … +
γ
1 1
2
2
3 3
1 1
2
2
3 3
,
,
,
,
92
STATISTICAL ARBITRAGE PAIRS

Again notice that if the stocks are cointegrated, then
becomes
zero, because
is zero. Therefore, when the stocks are cointegrated, the
spread of the portfolio is the same as the spread due to the specific
components.
Additionally, the spread series must be stationary for cointegration. This
will be true if the spread due to specific spread is stationary. The specific
spread will be stationary if the integration of the specific returns of the indi-
vidual specific returns of the stocks is stationary. This is indeed the assump-
tion that we make when relating APT with cointegration. Therefore, if this
assumption bears out, we will have satisfied all the necessary conditions for
cointegration.
Summary
The driving idea in the common trends model has been to view a given time
series as a sum of stationary and nonstationary components. The idea of
viewing a time series as a sum of component series for ease of analysis is in
fact a common practice. Notably, in the practical analysis of time series, the
convention is to make an implicit assumption that the series is composed of
trend, seasonal, and stochastic components. Arbitrage pricing theory de-
clares this idea of composition rather explicitly and takes on a construc-
tionist approach to modeling stock returns. Every risk factor in the APT
model is associated with a time series of returns. The weighted sum of these
series, with the factor exposures as weights, is the expected returns series for
a stock. To get the actual returns, we need to add the specific return series
to the expected returns.
Two stocks with identical risk factor exposures would therefore have
the same common factor returns. In other words, the common factor return
of a long–short portfolio of the two stocks is zero. The common factor con-
tribution to risk in this case is the least it can ever be, zero. Furthermore, if
the integration of the specific returns of the stocks is stationary, then the two
stocks are cointegrated. Thus, a key area to look for a measure of cointe-
gration is the risk factor exposure profiles of the stocks and how closely
aligned they are.
THE DISTANCE MEASURE
We are now ready to define the distance measure. Recall from the discus-
sions on the common trends model that the necessary condition for cointe-
gration is that the innovation sequences derived from the common trends
rcf
port
spreadt
cf
Pairs Selection in Equity Markets
93

must be perfectly correlated. We also established that the common factor re-
turn of the APT model might be interpreted as the innovations derived from
the common trends. The correlation between the innovation sequences is
therefore the correlation between the common factor returns. The closer the
absolute value of this measure is to unity, the greater will be the degree of co-
movement. The distance measure we propose is therefore exactly that: the
absolute value of the correlation of the common factor returns.
The formula for the distance measure is therefore given as
(6.12)
In APT terms, if xA and xB are the factor exposure vectors of the two stocks
A and B, and F is the covariance matrix, the distance measure may be cal-
culated as
(6.13)
Note that in Equation 6.13 we have used only common factor terms. The
specific variance contribution is not used.
INTERPRETING THE DISTANCE MEASURE
In previous discussions we hinted that the perfect alignment of the factor
exposure vectors, that is, a zero angle between them, is indicative of co-
integration. In this section we will show that the correlation measure as cal-
culated in Equation 6.13 could actually be interpreted as the cosine of the
angle between transformed versions of the factor exposure vectors corre-
sponding to the two stocks.
But why do we need to transform the factor exposure vectors? Can we
not directly measure the angle between them? We could do that but for the
fact that all factors in the multifactor model are not created equal. Returns
are more sensitive to changes in some factors versus the others. We therefore
need to transform from the space of factor exposure to the space of returns
and then measure the angle between the transformed vectors. We will dis-
cuss the exact nature of this transformation and show that correlation can
indeed be interpreted as the cosine of the angle.
ρ =
(
)(
)
x Fx
x Fx
x Fx
A
B
A
B
B
B
d A B
r
r
r
r
A
B
A
B
( , )
cov
,
var
var
=
=
(
)
( )
( )
ρ
94
STATISTICAL ARBITRAGE PAIRS

Calculating the Cosine of the Angle between
Two Vectors
It is useful at this point to define the inner product of two vectors. Given two
vectors eA and eB as follows:
(6.14)
The inner product between the two vectors is given by the formula
(6.15)
In matrix notation, the inner product may be represented as
, where
is the transpose of the vector. The length of a vector is the square root of its
inner product. Therefore, we have
(6.16)
With the preceding equations, we are now ready to calculate the angle be-
tween two vectors. The steps involved in calculating the angle between two
vectors are as follows.
Step 1. We first evaluate the unit vectors (vectors of length one) pointing
in the direction of the two vectors. We do this by scaling each
element of the vector by its length.
Step 2. The cosine of the angle between the two vectors is now the inner
product of the unit vectors pointing in their directions.
We will leave it to the reader to work out that the two steps
may be condensed into a single formula as given in Equation 6.17.
(6.17)
Example
Let us say we are required to calculate the cosine of the angle between the
vectors A = (0, 2) and B = (3, 0). Calculating the lengths of these vectors, we
have
cosθ =
(
)(
)
e e
e e
e e
A B
T
A A
T
B B
T
length e
e e
A
A A
T
(
) =
eB
T
e e
A B
T
e e
e e
e e
e e
A B
A B
A B
N
A
N
B
=
+
+ … +
1
1
2
2
e
e
e
e
e
e
e
e
A
A
A
N
A
B
B
B
N
B
=
…
(
)
=
…
(
)
1
2
1
2
,
,
,
,
,
,
Pairs Selection in Equity Markets
95

We now scale each vector by dividing every element in the vector by the
length of the vector. Denoting the unit vectors in small letters, we have
a = (0, 1)
b = (1, 0)
The cosine of the angle between the vectors is given by the inner product of
the unit vectors.
cosq = ab = 0.1 + 1.0 = 0
The value of the cosine is zero, indicating that the angle between the two
vectors is 90 degrees. The two vectors are indeed orthogonal to each other.
Geometric Interpretation
Key to doing the geometric interpretation is the idea of eigenvalue decom-
position of the covariance matrix F. A brief discussion on eigenvalue de-
composition is provided in the appendix. Let the eigenvalue decomposition
of F be given as UDUT. If xA and xB are the factor exposure vectors of the
two stocks, let us consider a transformation of the two vectors as shown in
Equations 6.18.
eA = xAUD1/2
(6.18)
eB = xBUD1/2
This is the transformation from the factor exposure space to the factor
return space. Now, using simple matrix manipulations it is easy to verify that
(6.19)
(6.20)
(6.21)
Using Equations 6.19, 6.18, and 6.19, the cosine of the angle between the
vectors eA and eB works out as follows:
e e
x F x
r
r
A B
T
A
B
T
A
B
=
=
(
)
cov
,
length e
x Fx
r
B
B
B
T
B
( ) =
=
( )
var
length e
x Fx
r
A
A
A
T
A
(
) =
=
( )
var
length
length
( )
( )
A
B
=
+
=
=
+
=
0
2
2
3
0
3
2
2
2
2
96
STATISTICAL ARBITRAGE PAIRS

(6.22)
This completes the geometric interpretation.
RECONCILING THEORY AND PRACTICE
So far we have established the basis for the distance measure in theory. We
have shown that the absolute value of the common factor correlation is a
good way to measure the degree of comovement in stock prices. Let us now
examine the practical issues surrounding it. There may be issues and sources
of error that we may not be able to mitigate entirely. However, being aware
of them and the risks they pose can provide insights into what can go wrong
during trading.
Stationarity of Integrated Specific Returns
We discussed earlier that the necessary condition for cointegration is that the
integration of the specific returns time series must be stationary. To verify
this directly means that we must evaluate the common factor and specific re-
turns for each time period. Alternately, this could be verified when per-
forming the cointegration tests.
Cointegration testing involves the estimation of the cointegration coef-
ficient and ensuring that the spread series of the long–short portfolio con-
structed with this ratio is indeed stationary. If the integration of the spread
series is nonstationary, this would show up in the spread series being non-
stationary. Readers can convince themselves of this by examining the obser-
vation made in the section Common Trends Model and APT. Thus, testing
for stationarity of the spread is sufficient to ensure that stationarity of the in-
tegrated specific returns, and the assumption that we make here is verified in
due course.
Deviations from Ideal Conditions
From an APT point of view we established that two stocks will be cointe-
grated if their factor exposure vectors are perfectly aligned. More precisely,
the common factor correlation between them must be +1 or –1. This is a
cov
,
var
var
ρ
=
(
)
( )
( )
=
r
r
r
r
A
B
A
B
cosθ =
(
)
( )
=
(
)(
)
=
e e
e
e
x Fx
x Fx
x Fx
A B
T
A
B
A
B
T
A
A
T
B
B
T
length
length
Pairs Selection in Equity Markets
97

rather tall order and is seldom satisfied in practice. Unless the stocks are
class A and class B shares of the same firm, it is unlikely that the stocks’ fac-
tor exposures will be perfectly aligned.
If two stocks do not have their factor exposures perfectly aligned, then
any long–short portfolio composed of the two stocks will have a nonzero
component for the common factor returns. Our model for cointegration re-
lies on a zero value for the common factor returns, and the violation of this
represents deviation from ideal conditions for cointegration. Stating the
above in formula form, we have
(6.23)
(6.24)
The value of
in Equation 6.24 is nonzero. Consequently, following the
logic from the observation in the section Common Trends and APT, the
common factor spread is also a nonzero quantity. It is helpful to write this
in equation form.
(6.25)
The common factor spread may very well be nonstationary, violating the
cointegration condition of spread stationarity. But can we still make do with
less than perfect conditions of cointegration? How do we quantify the devi-
ation? Let us say that the spread series is composed of a stationary compo-
nent (typically the specific spread) and a nonstationary component (typically
the common factor spread). Let the variances of the two components be
and
. Note that the variance of the nonstationary com-
ponent is specified for a time horizon T. Also, let t be the trading horizon. If
the change in the nonstationary component of the spread is small, we could
treat it more or less as a constant and say that we have a cointegrated pair.
A measure of the deviation from cointegration is captured in the signal-to-
noise ratio as given in Equation 6.26.
(6.26)
The ideal is to have the nonstationary component as close to zero as possi-
ble. If it is exactly zero, then the signal-to-noise ratio would be infinity. In
practice, a very large number for the ratio would make our assumption of
cointegration reasonable. Given that the variance of the nonstationary com-
SNR
t
=
σ
σ
stationary
nonstationary,
σ nonstationary,T
2
σ stationary
2
spread
spread
spread
t
t
cf
t
=
+
spec
rcf
port
r
r
r
cf
cf
portf
port
port
=
+
r
r
r
r
r
r
A
B
A
cf
B
cf
A
B
−
=
−
(
) +
−
(
)
γ
γ
γ
spec
spec
98
STATISTICAL ARBITRAGE PAIRS

ponent increases linearly with the trading horizon, then, all things being
equal, having a shorter trading horizon is definitely closer to the ideal con-
dition of cointegration. This is of course determined by the dynamics of the
spread and the rate at which the spread oscillates about the mean.
Based on Equation 6.25, the overall spread may also be interpreted as
the specific return spread with a varying mean that is dictated by the com-
mon factor spread. If the common factor spread is a nonstationary time se-
ries, then the overall spread is equal to the specific spread with a stochastic
drift to its mean value. Thus, deviation from ideal cointegration conditions
results in what we shall call mean drift. The fallout from mean drift is that
trading with symmetric bands may not be optimal because the movement of
the spread series may be skewed. The worse part is that it could skew either
way depending on the movement of the common factor spread, and it is not
possible to know in advance. Also, if the common factor spread is nonsta-
tionary, then the variance of the skew scales linearly with time. An impor-
tant insight to be gleaned in the process is that the mere passage of time
represents an increase in risk in pairs trading and must be taken into account
to design time-based stop orders.
Model Error
Model error occurs when our model specification is way off the mark. Let
us say that there is dramatic news that could potentially result in a drastic
change in fundamentals of a firm. The market immediately begins the
process of adjustment to the news, predicting in some sense where the fac-
tor exposures of the firm would be under the new circumstances.
In such cases where the expectation is for a dramatic change in the fac-
tor exposure, the common factor correlation evaluated before becomes
dated, and the correlation structure between the two stocks breaks down. It
is important to be aware of this and be constantly on the lookout for such
events when trading pairs.
Numerical Example
Consider three stocks A, B, and C with factor exposures in a two factor
model as follows:
xA = [1
1]
xB = [0.75
1]
xC = [1
0.75]
Let the factor covariance matrix F = .
.
.
.
0625
0225
0225
1024






Pairs Selection in Equity Markets
99

Step 1: Calculate the common factor variance and covariance.
(sqrt(.2099) is the volatility, 45.8%
(volatility of 41.3%)
(volatility of 39.2%)
Step 2: Calculate the correlation (absolute value of correlation is the distance
measure).
If we have to choose one pair for purposes of trading, based on the distance
measure, our choice would therefore be the pair (A, B).
Step 3: Calculate the cointegration coefficient. A detailed discussion on the
reasoning for the formula is provided in the next chapter.
Step 4: Calculate the residual common factor exposure in the paired port-
folio. This is the exposure that causes mean drift.
λAC
AC
C
=
=
=
cov(
)
var( )
.
.
.
1787
1539
1 1613
λAB
AB
B
=
=
=
cov(
)
var( )
.
.
.
1887
171
1 1032
corr A C
A C
A
C
,
cov
,
var
var
.
.
.
.
(
) =
(
)
( )
( )
=
×
=
0 1787
2099
171539
0 9431
corr A B
A B
A
B
,
cov
,
var
var
.
.
.
.
(
) =
(
)
( )
( )
=
×
=
0 1887
2099
171
0 9957
cov( ,
)
.
.
.
.
.
.
A C = [
]











=
1
1
0625
0225
0225
1024
1
75
1787
cov( , )
.
.
.
.
.
.
A B = [
]











=
1
1
0625
0225
0225
1024
75
1
1887
var( )
.
.
.
.
.
.
.
C = [
]











=
1
75
0625
0225
0225
1024
1
75
1539
var( )
.
.
.
.
.
.
.
B = [
]











=
75
1
0625
0225
0225
1024
0 75
1
171
var( )
.
.
.
.
.
A = [
]











=
1
1
0625
0225
0225
1024
1
1
2099
100
STATISTICAL ARBITRAGE PAIRS

expAB = [1
1] – 1.1032 × [0.75
1] = [.1726
–.1032]
expAC = [1
1] – 1.1613 × [1
.75] = [–.1613
.129]
Step 5. Calculate the common factor portfolio variance/variance of residual
exposure.
Step 6. Calculate the specific variance of the portfolio.
To simplify our illustration, let us assume the specific variance for all of the
stocks to be 0.0016.
= .0016 + 1.10322 × .0016 = .0035
= .0016 + 1.16132 × .0016 = .0037
Step 7. Calculate the SNR ratio with white noise assumptions for residual
stock return.
SNRAC
AC
AC
cf
=
=
=
σ
σ
spec
.
.
.
061
049
1 245
SNRAB
AB
AB
cf
=
=
=
σ
σ
spec
.
.
.
059
046
1 282
σ AB
spec =
=
.
.
0037
061
var
var
var
r
r
r
AC
A
AC
C
spec
spec
spec
(
) =
(
) +
(
)
γ 2
σ AB
spec =
=
.
.
00035
059
var
var
var
r
r
r
AB
A
AB
B
spec
spec
spec
(
) =
(
) +
(
)
γ 2
σ AC
cf
=
=
.
.
0024
049
var
.
.
.
.
.
.
.
.
.
rAC
cf
(
) = −[
]






−





=
1613
129
0625
0225
0225
1024
1613
129
0024
σ AB
cf
=
=
.
.
0021
046
var
.
.
.
.
.
.
.
.
.
rAB
cf
(
) =
−
[
]





−





=
1726
1032
0625
0225
0225
1024
1726
1032
0221
Pairs Selection in Equity Markets
101

Therefore, even on a signal-to-noise ratio basis the stock pair (A B) does bet-
ter than stock pair (A C). Notice that having a high value for the specific
risk/variance (provided it is stationary) is highly desirable as it improves the
SNR. A higher specific variance means higher stock volatility, indicating that
a high volatility environment is conducive for pairs trading.
SUMMARY
The candidate list of potentially cointegrated stock pairs can be com-
piled by the process of identifying similar stocks.
The notion of similarity is formalized using a distance measure between
two stocks.
The distance measure is based on an APT model possibly with funda-
mental risk factors.
The candidate list of pairs is determined by choosing pairs with distance
values within a certain threshold.
The distance measure is the absolute value of the common factor corre-
lation between the two stocks.
If the common factor correlation is +1 or –1 and the integration of the
specific return series of the stocks involved are stationary, then condi-
tions for cointegration are satisfied.
It may be possible to trade pairs of stocks even though they deviate from
ideal conditions of cointegration.
The signal-to-noise ratio as defined is a measure of the deviation from
the ideal condition of cointegration.
FURTHER READING MATERIAL
Cointegration Properties
Philips, P. C. B. and S. N. Durlauf. “Multiple Time Series Regression with Integrated
Processes,” Review of Economic Studies 53 (1986): 473–495.
Park, J. Y. S. Oularis and B. Choi. “Spurious Regressions and Tests for Co-integra-
tion” (CAE working paper 88–07, Cornell University, Ithaca, New York
(1988).)
Near Cointegration
Haldrup, Niels and Michael Jansson. “Spurious Regression, Co-integration and
Near Co-integration: A Unifying Approach” (working papers, DK-8000, De-
partment of Economics, University of Aarhus, Denmark, 1999.)
102
STATISTICAL ARBITRAGE PAIRS

APPENDIX: EIGENVALUE DECOMPOSITION
Consider a scalar l and a corresponding vector v. They are an eigenvalue,
eigenvector pair of a square matrix A if they satisfy the equation
Av = lv
The equation means that the vector v is special with respect to the matrix A.
Multiplying the vector with the matrix does not change the direction or ori-
entation of the vector. Its magnitude, however, is multiplied by the scalar l.
A square n × n matrix may have n eigenvalues l1,l2,...,ln and n correspon-
ding eigenvectors v1,v2,...,vn
Therefore
Av1 = l1v1
Av2 = lv2
M
Avn = lvn
Let us write this in matrix form. We construct a diagonal matrix D with the
eigenvalues forming the diagonal and a matrix U with each column corre-
sponding to an eigenvectors. Then
AU = UD
or
A = UDU–1
Note that we now have the matrix A in terms of its eigenvalues and eigen-
vectors. This is the eigenvalue decomposition of A. The covariance matrix F
has special properties, and in that case
U–1 = UT
and
F = UDUT
Pairs Selection in Equity Markets
103
