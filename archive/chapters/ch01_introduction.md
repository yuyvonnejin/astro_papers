# Chapter 1: Introduction

**Part 1: Background Material**

*Pages 16-26*

---

3
W
e start at the very beginning (a very good place to start). We begin with
the CAPM model.
THE CAPM MODEL
CAPM is an acronym for the Capital Asset Pricing Model. It was originally
proposed by William T. Sharpe. The impact that the model has made in the
area of finance is readily evident in the prevalent use of the word beta. In
contemporary finance vernacular, beta is not just a nondescript Greek let-
ter, but its use carries with it all the import and implications of its CAPM
definition.
Along with the idea of beta, CAPM also served to formalize the notion
of a market portfolio. A market portfolio in CAPM terms is a portfolio of
assets that acts as a proxy for the market. Although practical versions of
market portfolios in the form of market averages were already prevalent at
the time the theory was proposed, CAPM definitely served to underscore the
significance of these market averages.
Armed with the twin ideas of market portfolio and beta, CAPM at-
tempts to explain asset returns as an aggregate sum of component returns.
In other words, the return on an asset in the CAPM framework can be sep-
arated into two components. One is the market or systematic component,
and the other is the residual or nonsystematic component. More precisely, if
rp is the return on the asset, rm is the return on the market portfolio, and the
beta of the asset is denoted as b, the formula showing the relationship that
achieves the separation of the returns is given as
(1.1)
Equation 1.1 is also often referred to as the security market line (SML). Note
that in the formula, brm is the market or systematic component of the return.
b serves as a leverage number of the asset return over the market return. For
r
r
p
m
p
=
+
β
θ
CHAPTER1
Introduction

instance, if the beta of the asset happens to be 3.0 and the market moves
1 percent, the systematic component of the asset return is now 3.0 percent.
This idea is readily apparent when the SML is viewed in geometrical terms
in Figure 1.1. It may also be deduced from the figure that b is indeed the
slope of the SML.
qp in the CAPM equation is the residual component or residual return
on the portfolio. It is the portion of the asset return that is not explainable
by the market return. The consensus expectation on the residual component
is assumed to be zero.
Having established the separation of asset returns into two components,
CAPM then proceeds to elaborate on a key assumption made with respect to
the relationship between them. The assertion of the model is that the mar-
ket component and residual component are uncorrelated. Now, many a
scholarly discussion on the import of these assumptions has been conducted
and a lot of ink used up on the significance of the CAPM model since its in-
troduction. Summaries of those discussions may be found in the references
provided at the end of the chapter. However, for our purposes, the preced-
ing introduction explaining the notion of beta and its role in the determina-
tion of asset returns will suffice.
Given that knowledge of the beta of an asset is greatly valuable in the
CAPM context, let us discuss briefly how we can go about estimating its
value. Notice that beta is actually the slope of the SML. Therefore, beta may
be estimated as the slope of the regression line between market returns and
the asset returns. Applying the standard regression formula for the estima-
tion of the slope we have
4
BACKGROUND MATERIAL
FIGURE 1.1
The Security Market Line.
rp
brm
qp
Market Return
Asset Return
β
rm

(1.2)
that is, beta is the covariance between the asset and market returns divided
by the variance of the market returns.
To see the typical range of values that the beta of an asset is likely to as-
sume in practice, we remind ourselves of an oft-quoted adage about the
markets, “A rising tide raises all boats.” The statement indicates that when
the market goes up, we can typically expect the price of all securities to go
up with it. Thus, a positive return for the market usually implies a positive
return for the asset, that is, the sum of the market component and the resid-
ual component is positive. If the residual component of the asset return is
small, as we expect it to be, then the positive return in the asset is explained
almost completely by its market component. Therefore, a positive return in
the market portfolio and the asset implies a positive market component of
the return and, by implication, a positive value for beta. Therefore, we can
expect all assets to typically have positive values for their betas.
MARKET NEUTRAL STRATEGY
Having discussed CAPM, we now have the required machinery to define
market neutral strategies: They are strategies that are neutral to market re-
turns, that is, the return from the strategy is uncorrelated with the market re-
turn. Regardless of whether the market goes up or down, in good times and
bad the market neutral strategy performs in a steady manner, and results are
typically achieved with a lower volatility. This desired outcome is achieved
by trading market neutral portfolios. Let us therefore define what we mean
by a market neutral portfolio.
In the CAPM context, market neutral portfolios may be defined as port-
folios whose beta is zero. To examine the implications, let us apply a beta
value of zero to the equation for the SML. It is easy to see that the return on
the portfolio ceases to have a market component and is completely deter-
mined by qp, the residual component. The residual component by the CAPM
assumption happens to be uncorrelated with market returns, and the port-
folio return is therefore neutral to the market. Thus, a zero beta portfolio
qualifies as a market neutral portfolio.
In working with market neutral portfolios, the trader can now focus on
forecasting and trading the residual returns. Since the consensus expectation
or mean on the residual return is zero, it is reasonable to expect a strong
mean-reverting behavior (value oscillates back and forth about the mean
β =
cov
var
(
)
(
)
r r
r
p m
m
Introduction
5

value) of the residual time series.1 This mean-reverting behavior can then be
exploited in the process of return prediction, leading to trading signals that
constitute the trading strategy.
Let us now examine how we can construct market neutral portfolios
and what we should expect by way of the composition of such portfolios.
Consider a portfolio that is composed of strictly long positions in assets. We
expect that beta of the assets to be positive. Then positive returns in the
market result in a positive return for the assets and thereby a positive return
for the portfolio. This would, of course, imply a positive beta for the port-
folio. By a similar argument it is easy to see that a portfolio composed of
strictly short positions is likely to have a negative beta. So, how do we con-
struct a zero beta portfolio, using securities with positive betas? This would
not be possible without holding both long and short positions on different
assets in the portfolio. We therefore conclude that one can typically expect
a zero beta portfolio to comprise both long and short positions. For this rea-
son, these portfolios are also called long–short portfolios. Another artifact of
long–short portfolios is that the dollar proceeds from the short sale are used
almost entirely to establish the long position, that is, the net dollar value of
holdings is close to zero. Not surprisingly, zero beta portfolios are also
sometimes referred to as dollar neutral portfolios.
Example
Let us consider two portfolios A and B, with positive betas bA and bB and
with returns rA and rB
(1.3)
We now construct a portfolio AB, by taking a short position on r units of
portfolio A and a long position on one unit of portfolio B. The return on this
portfolio is given as rAB = –r.rA + rB. Substituting for the values of rA and rB,
we have
(1.4)
r
r
r
r
AB
A
B
m
A
B
= −
+
+ −
+
(
).
(
.
)
β
β
θ
θ
r
r
r
r
A
A m
A
B
B m
B
=
+
=
+
β
θ
β
θ
6
BACKGROUND MATERIAL
1The assertion of CAPM that the expected value of residual return is zero is rather
strong. It has been discussed extensively in academic literature as to whether this pre-
diction of CAPM is indeed observable. It is therefore recommended that we explic-
itly verify the mean-reverting behavior of the spread time series. In later chapters we
will discuss methods to statistically check for mean-reverting behavior.

Thus, the combined portfolio has an effective beta of –rbA + bB. This value
becomes zero, when r = bB/bA. Thus, by a judicious choice of the value of r
in the long–short portfolio we have created a market neutral portfolio.
Introduction
7
COCKTAIL CORNER
In cocktail situations involving investment professionals, it is fairly
common to hear the terms long–short, market neutral, and dollar neu-
tral investing bandied about. Very often they are assumed to mean the
same thing. Actually, that need not be the case. You could be long–
short and dollar neutral but still have a nonzero beta to the market. In
which case you have a nonzero market component in the portfolio
return and therefore are not market neutral.
If you ever encountered such a situation, you could smile to your-
self. Tempting as it might be, I strongly urge that you restrain yourself.
But, of course, if you are looking to be anointed the “resident nerd,”
you could go ahead and launch into an exhaustive explanation of the
subtle differences to people with cocktails in hand not particularly
looking for a lesson in precise terminology.

PAIRS TRADING
Pairs trading is a market neutral strategy in its most primitive form. The
market neutral portfolios are constructed using just two securities, consist-
ing of a long position in one security and a short position in the other, in a
predetermined ratio. At any given time, the portfolio is associated with a
quantity called the spread. This quantity is computed using the quoted prices
of the two securities and forms a time series. The spread is in some ways re-
lated to the residual return component of the return already discussed. Pairs
trading involves putting on positions when the spread is substantially away
from its mean value, with the expectation that the spread will revert back.
The positions are then reversed upon convergence. In this book, we will look
at two versions of pairs trading in the equity markets; namely, statistical ar-
bitrage pairs and risk arbitrage pairs.
Statistical arbitrage pairs trading is based on the idea of relative pricing.
The underlying premise in relative pricing is that stocks with similar char-
acteristics must be priced more or less the same. The spread in this case may
be thought of as the degree of mutual mispricing. The greater the spread, the
higher the magnitude of mispricing and greater the profit potential.
The strategy involves assuming a long–short position when the spread is
substantially away from the mean. This is done with the expectation that the
mispricing is likely to correct itself. The position is then reversed and prof-
its made when the spread reverts back. This brings up several questions:
How do we go about calculating the spread? How do we identify stock
pairs for which such a strategy would work? What value do we use for the
ratio in the construction of the pairs portfolio? When can we say that the
spread has substantially diverged from the mean? We will address these
questions and provide some quantitative tools to answer them.
Risk arbitrage pairs occur in the context of a merger between two com-
panies. The terms of the merger agreement establish a strict parity relation-
ship between the values of the stocks of the two firms involved. The spread
in this case is the magnitude of the deviation from the defined parity rela-
tionship. If the merger between the two companies is deemed a certainty,
then the stock prices of the two firms must satisfy the parity relationship,
and the spread between them will be zero. However, there is usually a cer-
tain level of uncertainty on the successful completion of a merger after the
announcement, because of various reasons like antitrust regulatory issues,
proxy battles, competing bidders, and the like. This uncertainty is reflected
in a nonzero value for the spread. Risk arbitrage involves taking on this un-
certainty as risk and capturing the spread value as profits. Thus, unlike the
case of statistical arbitrage pairs, which is based on valuation considerations,
risk arbitrage trade is based strictly on a parity relationship between the
prices of the two stocks.
8
BACKGROUND MATERIAL

The typical modus operandi is as follows. Let us call the acquiring firm
the “bidder” and the acquired firm the “target.” On the eve of merger an-
nouncement, the bidder shares are sold short and the target shares are
bought. The position is then unwound on completion of the merger. The
spread on merger completion is usually lower than when it was put on. The
realized profit is the difference between the two spreads. In this book, we
discuss how the ratio is determined based on the details of the merger agree-
ment. We will develop a model for the spread dynamics that can be used to
answer questions like, “What is the market expectation on the odds of
merger completion?” We shall also demonstrate how the model may be used
for risk management. Additionally, we will focus on trade timing and pro-
vide some quantitative tools for the process.
OUTLINE
The book provides an overview of two different versions of pairs trading in
the equity markets. The first version is based on the idea of relative valua-
tion and is called statistical arbitrage pairs trading. The second involves
pairs trading that arises in the context of mergers and is called risk arbitrage.
Even though they are commonly called arbitrage strategies in the industry,
they are by no means risk-free. In this book we take an in-depth look at the
various aspects of these strategies and provide quantitative tools to assist in
their analysis.
I must also quickly point out at this juncture that the methodologies dis-
cussed in the book are not by any measure to be construed as the only way
to trade pairs because, to put it proverbially, there is more than one way to
skin a cat. We do, however, strive to present a compelling point of view at-
tempting to integrate theory and practice. The book is by no means meant
to be a guarantee for success in pairs trading. However, it provides a frame-
work and insights on applying rigorous analysis to trading pairs in the eq-
uity markets.
The book is in three parts. In the first part, we present preliminary ma-
terial on some key topics. We concede that there are books entirely devoted
to each of the topics addressed, and the coverage of the topics here is not ex-
haustive. However, the discussion sets the context for the rest of the book
and helps familiarize the reader with some important ideas. It also intro-
duces some notation and definitions. The second part is devoted to statisti-
cal arbitrage pairs, and the third part is on risk arbitrage.
The book assumes some knowledge on the part of the reader of algebra,
probability theory, and calculus. Nevertheless, we have strived to make the
material accessible and the reader could choose to pick up the background
along the way. As a refresher, the appendix at the end of this chapter lists the
Introduction
9

basic probability formulas that the reader can expect to encounter in the
course of reading the book.
In terms of the sequence of chapters, we highly recommend that readers
familiarize themselves with the chapters on time series and multifactor mod-
els before getting on to statistical arbitrage pairs, as those ideas and techni-
cal terms are referenced quite frequently in the course of the discussions.
Concepts from Chapter 4, on Kalman filtering, are used in Chapter 12, re-
lated to smoothing risk arbitrage spreads. Other than the preceding de-
pendencies, the rest of the material is mostly self-contained.
AUDIENCE
This book is written to appeal to a broad audience spanning students, prac-
titioners, and self-study enthusiasts. It is written in an easy reading style, first
presenting the broad ideas and concepts and subsequently delving into the
details. The idea is to provide readers with the flexibility to revisit aspects of
the details on their own timetable. To further facilitate this, a bullet sum-
mary highlighting the key points is provided at the end of every chapter. The
book could serve as a reference text for students pursuing a degree in math-
ematical finance or be used as part of an advanced course for MBA students.
Also, the topics addressed in the book would be of keen interest not only to
academicians but also to traders and quantitative analysts in hedge funds
and brokerage houses.
The background material in Part 1 provides a primer on various subjects
that are drawn on in the course of the analysis. The background material
and the analysis methodology appear as a recurring theme in strategy analy-
sis and are generally applicable to other asset classes as well. Given this and
the easy readable style of the book, we hope that this book serves as a ref-
erence for investment professionals.
SUMMARY
The CAPM model helps separate out portfolio returns into a market
component and a residual component.
Portfolios with a zero market component are called market neutral
portfolios.
Market neutral strategies involve the trading of market neutral portfo-
lios, and the returns generated by such strategies are uncorrelated with
the market.
Pairs trading is a genre of market neutral strategies in which a portfolio
has only two assets.
10
BACKGROUND MATERIAL

In the book, we will discuss two classes of pairs trading strategies;
namely, risk arbitrage and statistical arbitrage.
FURTHER READING MATERIAL
CAPM
Elton, Edwin J. and Martin J. Gruber. Modern Portfolio Theory and Investment
Analysis, 4th Edition. (New York: John Wiley & Sons, Inc., 1991).
Fama, Eugene F. and Kenneth R. French. “The Cross-Section of Expected Stock Re-
turns.” Journal of Finance 47, no. 2 (June 1992): 427–465.
Market Neutral Strategies
Nicholas, Joseph G. Market Neutral Investing: Long/Short Hedge Fund Strategies.
(New York: Bloomberg Press, 2000).
Introduction
11

12
BACKGROUND MATERIAL
APPENDIX
Below are a few formulas on random variables that we are likely to en-
counter throughout the book.
DEFINITIONS
Let X, Y, and Z be random variables. Let (x1, y1, z1),(x2, y2, z2),...,(xN, yN,
zN) be N realization 3-tuples for these random variables.
Mean
The mean or expected value of X is denoted by E[X] = mx.
The estimated value of the mean of a random variable is known as the
average.
The formula for the average is
.
Variance
The variance of X is
.
The estimated value of the square root of variance is the familiar stan-
dard deviation.
Its value is calculated using the formula
.
Covariance
The covariance between X and Y is denoted as
.
An estimation of the covariance may be calculated using the formula
.
Correlation
The correlation between X and Y is
The formula for the estimate of correlation is given as
1
1
N
i
i
i
N
x
x
y
y
X
Y
(
)(
)
−
−
(
)(
)
=∑
avg
avg
stddev
stddev
corr( ,
)
cov( ,
)
var( ) var( )
X Y
X Y
X
Y
=
1
1
N
i
i
i
N
x
x
y
y
(
)(
)
−
−
=∑
avg
avg
cov( ,
)
X Y
E x
y
x
y
=
−
(
)
−
(
)
[
]
µ
µ
x
x
x
N
i
i
N
stddev
avg
=
−
=∑
1
2
1
(
)
var( )
X
E x
x
=
−
(
)




µ
2
x
x
N
i
i
N
avg =
=∑
1
1

The correlation between any two random variables is always a value be-
tween +1 and –1.
Every random variable is perfectly correlated with itself, that is, the cor-
relation is 1.0.
Two random variables are said to be uncorrelated when the correlation
between them is 0.
FORMULAS
If a, b are nonrandom numbers, then the following formulas hold:
E[aX + bY] = aE[X] + bE[Y]
var(aX + b) = a2 var(X)
var(X + Y) = var(X) + var(Y) + 2cov(X,Y)
var(X – Y) = var(X) + var(Y) – 2cov(X,Y)
cov(aX, bY) = abcov(X,Y)
cov(X,Y + Z) = cov(X,Y) + cov(X,Z)
corr(aX, bY) = corr(X,Y)
Introduction
13
