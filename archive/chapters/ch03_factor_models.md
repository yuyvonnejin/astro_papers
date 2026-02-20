# Chapter 3: Factor Models

**Part 1: Background Material**

*Pages 50-64*

---

37
CHAPTER3
Factor Models
INTRODUCTION
Factor models are models that are used to explain the risk/return character-
istics of assets. It is actually a rather loose term that serves to describe a wide
variety of models. However, all the models share the common characteristic
that they may be viewed as extensions to the CAPM model. The premise of
the CAPM model is that the returns of assets are explicable almost com-
pletely by the behavior of the overall market. Each asset is sensitive to the
market in its own characteristic way, and this sensitivity is termed beta.

Thus in the CAPM model there is a single explanatory factor and exposure
value; namely, the market return and beta. A natural extension to this idea
would then be to have multiple explanatory factors and exposure/sensitivity
values. For instance, it is possible to construe that the return on a stock de-
pends on the sector of the economy in which it operates, the market capi-
talization, and a good number of other explanatory factors that can be
drawn from the available repertoire of market variables. In this context of
multiple explanatory factors, the return of a stock would then be an aggre-
gate of the return contributions of the factors scaled according to the sensi-
tivity/factor exposure. Thus, the return of a stock in a factor model is
explained by the return contributions of the various factors.
Depending on the type of the factors used, factor models may be loosely
categorized into three main groups: statistical factor models, macro-
economic factor models, and fundamental factor models. The factors in a
statistical factor model are what we shall call eigen portfolios. They are a
set of building-block portfolios with the property that their returns are un-
correlated with each other. Also, the return on any portfolio can be ex-
pressed as a linear combination of the returns on the eigen portfolios.
However, the eigen portfolios are actually statistical artifacts deduced from
data, and interpreting the results is a task that is easier said than done. So,
when looking to answer questions from a valuation or a risk control stand-
point, one would have to examine the returns closely to answer the ques-
tion: What is the predominant theme or themes that characterize the eigen
portfolio? It is this problem of interpretation that makes the statistical fac-
tor models more of a black box and hard to use. Not surprisingly, the pref-
erence for practitioners has been models that allow them to specify the
factors (macroeconomic or fundamental) allowing for a more intuitive ex-
planation for the factor returns. These models are different from the statis-
tical factor model in that the role of the eigen portfolios is actually assumed
by some macroeconomic or fundamental variable that can be observed
directly.
The macroeconomic factor models are constructed using historical stock
returns and observable macroeconomic variables. An example of propri-
etary macroeconomic factor models is the Burmeister, Ibbotson, Roll, and
Ross (BIRR) model. The factors or attributes in such models typically in-
clude short-term bond yield changes, long-term bond yield changes, dollar
value versus other currencies, investor confidence, and changes in long-run
economic growth. In contrast to the macroeconomic model, the fundamen-
tal factor model uses company and industry attributes and market data as
raw descriptors to explain the returns. Examples of commercially available
models of this type are the BARRA and Wilshire Atlas models. The inputs
to these models are typically industry factors comprising the industries in
which the firms operate, and other fundamental factors like price/earnings
38
BACKGROUND MATERIAL

ratio, the price/book ratio, attributes relating to the capital structure of the
firm like debt/equity ratios, and the like.
Even though there exists a wide variety of models, it may not be neces-
sary to discuss each of the models on an individual basis. The theoretical un-
derpinning for the models is provided by arbitrage pricing theory (APT).
Thus, by treating the factors used as inputs in an abstract way and dis-
cussing arbitrage pricing theory, we can cover a lot of ground on the behav-
ior and use of these different models.
ARBITRAGE PRICING THEORY
Arbitrage pricing theory was originally proposed by Stephen A. Ross in 1976.
Unlike the preceding introduction, in which APT was presented as an exten-
sion of CAPM, the original proposal by Ross is actually embedded in an ar-
bitrage argument and is appropriately reflected in the name of the theory.
In this chapter, however, we will avoid an elaborate discussion on the foun-
dations of APT. For that, we direct the reader to the material listed in the ref-
erences. Instead, we will provide simple definitions and focus on a few
applications to familiarize the reader with the concepts and their application.
In the multifactor framework, an asset is fully characterized by its fac-
tor exposure/sensitivity profile. The contribution to the overall asset return
due to each factor is commensurate with the exposure/sensitivity of the asset
to the different factors. The total return is the aggregate of the contributions.
Therefore, if APT was to be summed up in one sentence, it would probably
be something like this: “Give me the risk factor profile of a security, and I
will tell you all about its risk and return characteristics.” Let us now describe
some terminology and notation surrounding APT.
We will first start with risk factor exposures. Keeping with the idea of
APT being an extension of the CAPM model, let us denote the factor expo-
sures as
. If
denote the return contribu-
tions of each factor, then the return on the stock is given as
r = b1r1 + b2r2 + b3r3 +...+ bkrk + re
(3.1)
where re is the idiosyncratic return or specific return on the stock that is not
explicable by the factors in the model. One of the key assumptions of APT
is that the specific return for a given stock is uncorrelated with both the fac-
tor returns and the specific returns of any other stock.
Let us now focus on the evaluation of risk. The risk in a stock is meas-
ured as the variance of the return. The variance of return may in some ways
be likened to the range of possible values that the return can assume. A small
variance is indicative of a narrow range and therefore lower risk, whereas a
large variance or wide range is indicative of higher uncertainty in the returns
r r
r
rk
1
2
3
,
,
,
,
…
(
)
β
β
β
β
1
2
3
,
,
,
,
…
(
)
k
Factor Models
39

and therefore greater risk. This approach to measuring risk as the second
moment of the return distributions was originally proposed by Markowitz,
in the context of portfolio optimization. The Markowitz approach to port-
folio design is also sometimes referred to as mean-variance optimization
and was awarded the Nobel Prize in economics. Today it has become com-
mon practice to use the variance of the return as a measure of risk. We will
also keep with this practice and illustrate how risk/variance of return is cal-
culated in the APT framework. We do this by way of an example. Let us
consider an APT model with two factors.
The returns on the stock in the two factor model case is given as
r = b1r1 + b2r2 + re
(3.2)
The risk is then measured as the variance of this return. To evaluate it, let us
first expand the squared return of the stock using the algebraic identity
(3.3)
We then have
(3.4)
Applying expectations on both sides and using the formulas in the appendix
in the first chapter, we have
(3.5)
Note that since re is uncorrelated with both r1 and r2, the terms with their
products do not feature on the value for the variance. Also, Equation 3.5 can
be written in matrix form as follows:
(3.6)
Notice the structure of the equation. We have the factor exposure pro-
file and its transpose on either side of a square matrix. This square matrix is
structured such that it has the variance of the factor returns on its diagonal
and the covariance as the off-diagonal elements. It is also commonly referred
to as the covariance matrix of factor returns and plays a central role in the
calculation of the risk of the security. We can simplify the notation for risk
even further:
var
var
cov
,
cov
,
var
var
r
r
r r
r r
r
re
( ) = [
]
( )
(
)
(
)
( )
















+
( )
β β
β
β
1
2
1
1
2
1
2
2
1
2
var
var
var
cov
,
var
r
r
r
r r
re
( ) =
( ) +
( ) +
(
) +
( )
β
β
β β
1
2
1
2
2
2
1
2
1
2
2
r
r
r
r r
r r
r r
r
e
e
e
2
1
2
1
2
2
2
2
2
1
2 1 2
1 1
2 2
2
2
2
2
=
+
+
+
+
+
β
β
β β
β
β
a
b
c
a
b
ab
ac
bc
c
+
+
(
)
=
+
+
+
+
+
2
2
2
2
2
2
2
40
BACKGROUND MATERIAL

var(r) = eVeT + var(re)
(3.7)
where V is the covariance matrix and e is the factor exposure vector. Also
note from Equation 3.7 that the variance of the return is expressed as a sim-
ple sum of two terms. The first term is the variance due to the common fac-
tors, and the second term is the idiosyncratic/specific variance. Also, given
that the standard deviation is the square root of variance, Equation 3.7 may
also be written as
(3.8)
One can easily remember the formula by drawing parallels between this and
the Pythagorean theorem from high school geometry. The standard devia-
tions may be represented as the sides of a right-angled triangle as shown in
Figure 3.1. In practice, it turns out that the specific variance is the smaller
component of the total variance, and a significant portion of the total vari-
ance is explained by the common factor variance. Note that key to the eval-
uation of the common factor variance is the knowledge of the covariance
matrix of factor returns.
So, how is the covariance matrix calculated in practice? If we have a
sample of past historic factor returns, then it is a simple matter of using the
formulas in the appendix of the first chapter to evaluate each of the entries
of the covariance matrix. The question therefore now becomes, how do we
get a sample of past historic factor returns? To do this, we first write out
the linear equations for the return of each stock with known stock returns,
treating the factor returns as unknown variables. Next, we solve this system
of equations to obtain an estimate of the factor and specific returns. We
now have the past factor returns that may be used to estimate the covariance
matrix.
In other words, the covariance matrix can be deduced from the factor
returns. The converse of this statement is also true. Knowledge of the
σ
σ
σ
ret
cf
specific
2
2
2
=
+
Factor Models
41
FIGURE 3.1
The Risk Diagram.
σcommon factor
σspecific
σtotal

covariance matrix with the factor exposures and specific variances is suffi-
cient for us to deduce the vector of expected factor returns. The reader is re-
ferred to the book by Grinold and Kahn on how that is done. Consequently,
knowledge of the factor covariance matrix and the specific variances is suf-
ficient in order to specify an APT model completely. With that said, let us
formally list the parameters that are typically provided in the specification of
a factor model. They are as follows:
Factor Exposure Matrix. This is the matrix of exposure/sensitivity fac-
tors. If there are N stocks in our universe and k factors in the model, we
can construct a N × k matrix with the exposures for each stock in a row.
Let us denote this matrix as X.
Factor Covariance Matrix. This is denoted as V.
Specific Variance Matrix. This is the specific variance for each of the N
stocks assembled in an N × N matrix with the specific variances on the
diagonal. Because the specific variances are assumed to be uncorrelated,
the nondiagonal elements are zero. This matrix is denoted as ∆.
Of the three parameters, the factor covariance matrix is by far the most in-
teresting. We will therefore discuss some of the properties of the covariance
matrix in its own section.
THE COVARIANCE MATRIX
The factor covariance matrix plays a key role in the determination of the
risk. It is in fact a square matrix. In a model with k factors, the dimensions
of the covariance matrix is k × k. The diagonal elements form the variance
of the individual factors, and the nondiagonal elements are the covariances
and may have nonzero values. A nonzero covariance implies that the returns
of two explanatory factors share some correlation. For example, consider
the situation where market capitalization and the leverage of the firm are
used as explanatory variables. It is not uncommon within an industry to find
that the small cap names have a high amount of leverage. If we assume that
the small cap names outperformed the overall market, then we can expect to
see a nonzero correlation between the returns attributed to the leverage and
capitalization factors. Hence, it is possible to have nonzero entries in the off-
diagonal elements of the covariance matrix.
The covariance matrix is also symmetric. This is self-evident because
the (i,j)th element and the (j,i)th element contain the entry for the covari-
ance between the ith factor and the jth factor and are therefore the same.
Additionally, the covariance matrix is also positive definite. This means
42
BACKGROUND MATERIAL

that the matrix has a square root; that is, V = B2 for some B, where V, B are
matrices.
Consider the situation where we are required to evaluate the covariance
between the returns of securities A and B. Let eA and eB be the factor expo-
sure vectors for the two stocks. Adapting the formula for variance previously
discussed, we have the covariance as
(3.9)
We can therefore calculate the covariance between all the securities in our
universe and make them entries in a covariance matrix. This matrix would
come in handy to evaluate correlations between securities. Note that if the
total universe of securities is about 5000 stocks, then the covariance matrix
for the list is a square matrix with 25 million entries. Calculating the vari-
ance and covariance of each stock pair individually by sampling past data
can be a tedious endeavor. Armed with the factor exposure vectors and the
factor covariance matrix, the covariance and correlations between securities
may be calculated readily. Thus, the use of the factor covariance matrix re-
duces the complexity of evaluating the correlations between securities in a
dramatic way. Even so, the full and complete covariance matrix for all the
stocks in the universe is given by
CovMatrix = XVXT
(3.10)
It is also prudent to be aware of certain potential issues when working with
the factor covariance matrix. For example, it is not uncommon in invest-
ment circles to hear someone say, “But you don’t want to be mining the co-
variance matrix!” Let us examine what they mean by that. Mining here
refers to data mining, albeit with a negative connotation. The word is used
synonymously with bias, indicating that since the covariance matrix is de-
duced from historical data, the values are a reflection of the past and may
not hold going forward. While the empirical observation has been that the
covariance matrices are relatively stable, it is still subject to the fact that the
values used in the covariance matrix may not be exact, and it may be useful
to do some sensitivity analysis on applications where we use the covariance
matrix. It is probably worthwhile to also bear in mind that along with the
covariance matrix, the specific variance is also backward looking and is
subject to the “mining syndrome.”
Another issue that is commonly cited with regard to the covariance ma-
trix and its use is the underlying assumption of the Gaussian distribution for
the computed variance. The so-called fat tails that are ubiquitous in the vari-
ance of returns in financial time series are not accounted for by the model.
cov(
,
)
r
r
e Ve
A
B
A
B
T
=
Factor Models
43

Nevertheless, in the absence of any information whatsoever, the covari-
ance matrix serves as a critical piece of information to assess correlations be-
tween securities and for use in factor models. Careful use of the covariance
matrix can help keep the reconciliation process between the risk and return
of a large universe of securities tractable.
Example
Factor exposure for stock A in two-factor model = (0.5, 0.75)
The specific variance on stock A = .0123
The factor covariance matrix for the two-factor model is =
The variance of return for the stock
= .0901 + .0123
= .1024
The square root of the variance is the standard deviation = .32, or 32%.
Thus, stock A has a volatility value of 32%.
Factor exposures for stock B in the two-factor model = (0.75, 0.5)
Covariance between stocks
APPLICATION: CALCULATING THE RISK ON
A PORTFOLIO
In the earlier sections we discussed how the APT model may be used to cal-
culate the risk on a particular asset. Now we will focus on assessing the risk
of an entire portfolio. Just as with a single security, the risk can be ex-
pressed as a sum of two components; namely, common factor risk and spe-
cific risk. We will adopt the approach in which we reason out the formulas
for each of these components, leading in turn to the expression for the risk
in a portfolio.
Let us start with the common factor variance for a security, which can
be computed if we know the factor exposures for the security and the factor
covariance matrix. The logic to evaluate the common factor variance for the
A
B
 and
= [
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
0 5
0 75
0625
0225
0 225
1024
0 75
0 5
0 0801
.
.
.
.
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
+
0 5
0 75
0625
0225
0225
1024
0 5
0 75
0123
.
.
.
.
.
.
.
.
.
.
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
44
BACKGROUND MATERIAL

portfolio is also along the same lines. If we are able to evaluate the net fac-
tor exposure for the portfolio, then we can treat it as a single security and
evaluate the common factor variance using the formula discussed in the pre-
vious section. Let us therefore concentrate our efforts on the evaluation of
the factor exposure for the portfolio. The factor exposure of the portfolio is
simply the weighted sum of the factor exposures of all the securities in it.
The weight to be used for the exposure of each security is determined by the
weight of the security in the portfolio.
Let us consider a portfolio composed of two securities, A and B, with
exposure vectors given by eA and eB. Let the weights of the two securities in
the portfolio be hA and hB, respectively. The exposure vector of the portfo-
lio is given as
ep = hAeA + hBeB
(3.11)
Assuming a two-factor model and writing out the formula in matrix form,
we have
Factor Models
45
TALKING POINTS
Bear in mind that the APT model is a linear model; that is, the return
is a linear combination of factor returns. Is that a limitation of the
model? Some would argue that linearity in returns is probably valid
only in a fixed range of values for the factor exposures. As the values
stretch more and more to the extremes, linearity leads to progressively
poor predictions of asset returns. This is akin to quite a few phenom-
ena encountered in the physical sciences where linear relationships are
valid only in a certain operating range.
With that said, if you happen to find yourself in a finance confer-
ence, in the middle of a discussion on APT at cocktail hour, here is
something to try out. Look to a distance, put a finger to your cheek
and proclaim wistfully, “I wonder what the consequences are of ne-
glecting the potentially inherent nonlinearities in the modeling
process. . . .”
In all likelihood, this will cause a whole lot of other people to also
wonder with you. If, however, someone were to probe further and ask
you to elaborate on your musings, you could always pretend to recog-
nize someone at a distance, smile politely, and excuse yourself, saying
that you need to mingle.

(3.12)
or
ep = hX
(3.13)
That is, the exposure of a portfolio is given by the matrix product of the
holdings vector and the exposure matrix. Using the value in Equation 3.13
for the factor exposure of the portfolio, the common factor variance is given
by substituting the calculated exposure value:
(3.14)
Performing the substitutions and applying the matrix identity on the trans-
pose of a matrix product, we have
(3.15)
Let us now tackle the specific risk component. The specific risk is calculated
as the variance of the specific return. Now, the specific return on the port-
folio is the sum of the specific returns of the assets in the portfolio weighted
by the share of the security in the portfolio holdings. Also, note that by
model assumptions the specific returns of the securities are uncorrelated
with each other. If the returns are uncorrelated with each other, then the
overall variance is a weighted sum of the individual specific variances. In the
preceding two-security example, the specific variance is given as
(3.16)
Writing this out in matrix form, we have
(3.17)
or
(3.18)
Adding it all together we are now able to put down an expression for the
total risk in a portfolio based on the portfolio holdings and the parameters
of the APT model. The risk/portfolio variance is therefore given as
σ specific
2
= h hT
∆
σ specific
2
1
2
1
2
0
0
= [
]
(
)
(
)
















h
h
r
r
h
h
e A
e B
var
var
,
,
σ specific
2
1
2
2
2
=
(
) +
(
)
h
r
h
r
e A
e B
var
var
,
,
σ cf
T
T
hXVX h
2 =
σ cf
p
p
T
e Ve
2 =
e
h
h
p
A
B
A
A
B
B
= [
]








β
β
β
β
,
,
,
,
1
2
1
2
46
BACKGROUND MATERIAL

(3.19)
The formula to evaluate the variance may be easily adapted to evaluate the
covariance between two portfolios. We will leave it to the reader to reason
out that the covariance between two portfolios Y and Z is given by
(3.20)
In any case, the formula for variance in Equation 3.20 can be used to calcu-
late the risk in a portfolio.
Assuming normality, a two-standard-deviation movement on either side
of the daily mark to market should be able to catch the price movement for
the next day, 95 percent of the time. Yet in practice that may not turn out
to be the case. Let us therefore examine the points of failure of the model.
We start by listing the inputs to the risk calculation and then examine the
different scenarios. The key inputs are the factor exposures and the covari-
ance matrix.
When a big news event occurs with respect to a particular stock, the fac-
tor exposures that we use in the model for that stock are no longer valid. The
market now trades on the expectation that the factor exposures after the news
event are likely to be a lot different. The covariance structure between the fac-
tors is still intact. In any case, since the factor exposure input to the risk model
is no longer valid, the calculation breaks down for that particular stock.
The second scenario is the occurrence of a scenario-altering, huge macro-
economic event, for example, relating to interest rates. The big event typi-
cally manifests itself in the form of a liquidity crisis. In these situations, the
covariance structure breaks down, leading to the breakdown of the model.
Another explanation for observing price moves of more than two stan-
dard deviations of that expected by the Gaussian assumption is attributed to
the nonnormal fat-tailed distribution of asset returns observed in practice.
This can be somewhat addressed by calibrating the number of standard de-
viations to use in our assessment of the range of price movement. It is there-
fore important that users of the multifactor technology also be aware of the
potential points of failure in the model.
APPLICATION: CALCULATION OF
PORTFOLIO BETA
The topic of this section is more of a misnomer, and it likely to strike the
reader as an anomaly. We had earlier stated that the APT is a more
cov
,
r
r
h XVX h
h
h
Y
Z
Y
T
Z
T
Y
Z
T
(
) =
+
∆
σ
σ
σ
portfolio
specific
2
2
2
=
+
=
+
cf
T
T
T
hXVX h
h h
∆
Factor Models
47

advanced version of CAPM. Then, if we have access to the APT model, why
would we want to calculate the parameters of a simpler CAPM model? Is
that not going back full circle? That would indeed be true. However, if we
are looking to hedge our portfolio with the market portfolio, then the hedge
ratio that provides the best possible hedge is given by the beta of the port-
folio. Therefore, it does make sense to calculate beta. While the title may as
well read “Determination of Hedge Ratio,” having the word beta in the title
helps make the association between beta and the hedge ratio explicit.
To see the relationship between beta and the hedge portfolio, consider
the linear combination of the two portfolios in the ratio 1:l. The return of
the linear combination is given by rp – lrm, where rp is the return on the port-
folio and rm is the return on the market. The value of l that results in the least
return variance of the combined portfolio is indeed the best hedge ratio. To
evaluate the variance of the return, we will apply the algebraic identity
(3.21)
to the combined portfolio.
(3.22)
Applying expectations on both sides and using the formulas in the appendix
of Chapter 1, we have
(3.23)
To find the value for l that minimizes the variance, we differentiate with
respect to l and equate the differential to zero. It is easy to then see that
(3.24)
Equation 3.24 also happens to be the definition of beta, and we therefore
conclude that beta is the best hedge ratio. Equation 3.24 is composed of the
covariance and the variance terms, which we know how to evaluate in the
APT framework. Applying the substitutions, we have
(3.25)
λ =
+
+
e Ve
h
h
e Ve
h
h
p
m
T
p
m
T
m
m
T
m
m
T
∆
∆
λ =
(
)
( )
cov
,
var
r
r
r
p
m
m
var
var
var
cov
r
r
r
r
r r
p
m
p
m
p m
−
(
) =
( ) +
( ) −
(
)
λ
λ
λ
2
2
r
r
r
r
r r
p
m
p
m
p m
−
(
)
=
+
−
λ
λ
λ
2
2
2 2
2
a
b
a
b
ab
+
(
)
=
+
+
2
2
2
2
48
BACKGROUND MATERIAL

where ep and em are the factor exposures of the portfolio and the market,
and hp and hm are their respective holdings vectors. We are thus able to eval-
uate the optimal hedge ratio.
APPLICATION: TRACKING BASKET DESIGN
A tracking basket is a basket of stocks that tracks an index. If the basket is
the same as the index, then the prices of both will be the same at all times.
However, if the tracking basket is composed of fewer stocks than the index,
then there is likely to be tracking error; that is, the returns for the tracking
basket are not exactly the same as the returns for the index. The discrepancy
in the returns is expressed in terms of tracking error.
Tracking error may be defined as the standard deviation of the differ-
ence in the return between the tracking basket and the index. In the defini-
tion of tracking error, the mean value of the difference is assumed to be zero.
To see this more clearly, consider a long–short portfolio where we are long
the index and short the tracking basket. The expectation is that the return on
the index and tracking basket is the same. Therefore, a profit made on one
leg of the portfolio is likely to be neutralized by an equal loss on the
other leg. The expected value of total return on the portfolio is therefore
zero. However, while the expected return is zero, it is possible for the actual
return value to be a nonzero value. The extent of this variation from zero is
captured by the standard deviation of returns of the long–short portfolio
and forms a measure of the tracking error.
A natural deduction from the preceding discussion is that the design of
a tracking basket involves designing a portfolio such that it minimizes the
tracking error. Writing out the equations for the variance of the error in re-
turns, we have
(3.26)
where rp is the return on the tracking basket and rm is the return on the mar-
ket. Expanding the terms using APT constructs, we have
(3.27)
Bear in mind that there are some constraints on the values of hp; that is,
some of them are forced to have zero values even though they are part of the
index.
h XVX h
h
h
m
T
p
T
m
p
−
+
[
]
∆
2
Min: h XVX h
h
h
h XVX h
h h
m
T
m
T
m
m
T
p
T
p
T
p
p
T
+
+
+
−
∆
Min: E r
r
r
r
r r
m
p
m
p
m p
−
(
)
=
( ) +
( ) −
(
)
2
2
var
var
cov
Factor Models
49

Note that in Equation 3.27, the variance of the market portfolio is not
at all affected by changing the composition of the tracking basket. The
only two terms that are affected when we change the tracking basket com-
position is the tracking basket variance and the covariance term. Therefore,
minimizing the tracking error is equivalent to minimizing the sum of the
two terms.
The error variance may also be viewed as a sum of two components;
namely, a common factor component and a specific component. Now, if we
were to design the tracking basket such that the factor exposures of the bas-
ket match the factor exposures of the index exactly (even though their con-
tents may not be identical), then the common factor component goes to
zero. We are now left only with the specific components of the variance. Re-
call from our earlier discussion that the contributions to the total variance
from the specific components are a lot less than they would be from the com-
mon factor component. Furthermore, if the two portfolios are highly diver-
sified, the expected value of the specific returns on the portfolios is zero.
Hence, the tracking error contribution in this case is solely due to the dif-
ferent specific returns in the portfolios. It is now easy to appreciate that a
good starting point to the design of tracking baskets will ensure that the fac-
tor exposures match as closely as possible. Hence, APT constructs may be
used to design tracking baskets.
SENSITIVITY ANALYSIS
In our discussion on the covariance matrix we talked about the mining syn-
drome, the idea being that the estimation of the covariance matrix is biased
to the past and may not hold going forward into the future. This apprehen-
sion may be objectively examined by studying the stability of the covariance
matrix.
One approach would be to estimate a sequence of covariance matrices
and study the variations between two consecutive ones. The extent to which
the variations affect the particular situation—say, the evaluation of beta, the
measurement of risk, or the design of tracking baskets—may be gauged by
perturbing the current covariance matrix with the sequence of observed
changes and running the calculations with the perturbed matrix.
This results in a set of values for the estimated parameter. We can then
treat the set of values as realizations from a probability distribution and get
an idea of the error in our estimates using the current covariance matrix to
help us quantify the extent of uncertainty due to the mining syndrome.
50
BACKGROUND MATERIAL

SUMMARY
Factor models are models that are used to explain the risk return char-
acteristics of assets and come in many flavors.
Even though the details may vary, factor models are firmly based on the
principles of arbitrage pricing theory (APT).
A factor model is considered fully specified by the factor exposures, the
factor covariance matrix, and the specific variance matrix.
A factor model may be used as a framework to estimate many com-
monplace parameters that may be needed in the course of the investment
process.
Examples of such computations include the estimation of risk on a port-
folio, the evaluation of portfolio beta, and computing the contents of a
tracking basket.
The factor covariance matrix is a crucial piece of information that the
factor model provides. However, it must be used with care.
FURTHER READING MATERIAL
King, Benjamin F. “Market and Industry Factors in Stock Price Behavior.” Journal
of Business 39, no. 1 (1966): 139–190.
Ross, Stephen A. “The Arbitrage Theory of Capital Asset Pricing.” Journal of Eco-
nomic Theory 13 (1976): 341–360.
Jarrow, Robert and Andrew Rudd. “A Comparison of the APT and CAPM: A
Note.” Journal of Banking and Finance 7, no. 3 (1983): 295–303.
Grinold, Richard C. and Ronald N. Kahn, Active Portfolio Management, Second
Edition. (New York: McGraw-Hill, 1999).
Factor Models
51
