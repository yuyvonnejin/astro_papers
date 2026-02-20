# Chapter 11: The Market Implied Merger Probability

**Part 3: Risk Arbitrage Pairs**

*Pages 184-201*

---

171
INTRODUCTION
The spread value in a merger deal is a measure of the profit potential of a
trade. Knowledgeable players in the marketplace are likely to carefully assess
the profit potential and inherent risks and put on a position according to
their judgements. If the value of the spread is large and the risks inherent in
CHAPTER11
The Market Implied
Merger Probability

the successful completion of the merger are small, then we can expect that
the players would put on a large position causing the spread to narrow. If,
however, the value of the spread narrows disproportionate to the risks, then
we can expect some profit taking causing the spread to widen. If there are
sufficient players in the marketplace engaging in risk arbitrage, the spread
would then in some sense represent the consensus estimate of the risk in-
volved in the deal and thereby the odds of successful completion of the
merger. Therefore, it makes sense to construct models to estimate the odds
of merger success taking the value of the spread into account.
In this chapter, we discuss a method to assess the probabilities of merger
as reflected by the spread between the stock prices of the merging compa-
nies. The method is based firmly on the classical results of the Arrow-Debreu
theory of contingent claims. The probabilities derived are called risk neutral
probabilities.
Risk neutral probabilities calculated for a merger are in many ways sim-
ilar to the implied volatility parameter encountered in option pricing. For
purposes of option pricing, stock price movement is modeled as a log-
normal process. One of the important parameters of the log-normal process
is its standard deviation. This standard deviation is commonly termed
volatility. The volatility of the underlying stock plays a crucial role in the
pricing of an option. Conversely, the price of an option quoted in the mar-
ketplace implies a certain volatility that when plugged into the option pric-
ing model results in the quoted option price. This volatility implied by the
option price is called the implied volatility.
In an analogous fashion, the probability of merger success as implied by
the observed spread may be calculated. Note that both implied volatility and
the merger probability specify probability distributions. Furthermore, they
are both calculated from values observed in the marketplace, and therein lies
the similarity between the two constructs. A key question, however, pertains
to the premise of the chapter. What is the value in knowing the market im-
plied probability of merger? Well, if one has a view based on independent re-
search that the true chance of merger success is better than the implied
probability, then entering into a trade may have a good risk–reward profile.
Thus, knowing the probability of merger can provide value in making in-
vestment decisions.
The implied probability of deal success can also prove useful in the area
of risk management. The risk manager is typically charged with assessing the
risk in multiple portfolios running multiple strategies. Unlike the risk arbi-
trage traders, risk managers are not disposed to know the intimate details of
every deal in the risk arbitrage portfolio. Using the market-implied proba-
bilities, the risk manager will be able to design meaningful value at risk
(VAR) measures for such deals. The VAR plays a key role in determining the
172
RISK ARBITRAGE PAIRS

1The reasoning stems from the maximization of a linear utility function resulting in
a linear program with constraints. The weights happen to be the values of the dual
variables in the solution of the linear program. This work by Arrow and Debreu was
awarded the Nobel Prize in Economics.
reserve capital requirements for a bank. The requirements for reserve capi-
tal are designed to help markets survive extreme conditions by making sure
(to some extent) that the counterparties in a trade have enough reserve cap-
ital to meet their obligations. Ideally, we would like the reserve capital to be
the proverbial Goldilocks value, not too little and not too much. If the risk
measurement is too conservative, then we will need to post more reserves,
leading to underutilization of capital. If it is too aggressive, then we may not
have enough reserves to meet obligations during extreme moves. We will
propose a practical value at risk measurement approach for risk arbitrage
deals, based on the merger probabilities.
The chapter is organized as follows. First, we discuss briefly the Arrow-
Debreu theory, which forms the basis for our probability measure. We then
describe the single-step model for measuring merger probability success. The
single-step model is then extended to multiple steps. Subsequently, we rec-
oncile between the proposed theory and practice. This is followed by an ex-
ample application to risk management.
IMPLIED PROBABILITIES AND
ARROW-DEBREU THEORY
The purpose of this section is not so much to provide a formal description
of the Arrow-Debreu theory as much as to provide a flavor for it. Let us con-
sider the scenario that involves placing bets on a set of outcomes. Examples
of such events could be a boxing match or a horse race. In these cases, the
set of outcomes is finite and well defined. We will use the horse race exam-
ple for purposes of illustration. Important to the discussion is the notion of
betting. If, for example, the bet is placed in favor of a horse and it wins the
race, then the reward is the payoff from the bet. If it happens to lose, then
here, too, the reward is the payoff from the bet, except that the payoff is
probably zero dollars. Thus, a bet is completely defined when we specify the
payoff for every possible outcome. To place a bet, one has to put up the
stake money. This is specified by the bookie.
The Arrow-Debreu theory states that the full and complete specification
of bets with the stake money and the payoff for each outcome automatically
implies a probability for a particular outcome.1 Additionally, the stake
The Market Implied Merger Probability
173

money must be the probability weighted payoff (also called the expected
payoff) across all outcomes. Also, if it so happens that a single set of prob-
ability weights is not able to account for the entire set of bets, then arbitrage
opportunities exist.
According to the theory, the probabilities are derived such that any two
bets with the same expected payoff have the same current value. It may be
that one of the two bets yields the expected payoff almost certainly and the
risk associated with it is minimal when compared to the other bet. This
scheme, however, treats both bets on an equal footing; that is, we are neu-
tral to risk. For this reason, the set of probabilities that are implied by the
definition of the bets are called risk neutral probabilities.
Continuing with the horse race example, let us say that the odds given
by the bookie for the horse race is as follows: 3 to 5 in favor of NiceAnd-
Easy, 2 to 3 in favor of WindSlicer, and 1 to 2 in favor of ButterBiscuit. For
instance, a successful bet of one dollar on ButterBiscuit returns the stake plus
two dollars, which is a total of three dollars. The terms of the bets are pre-
sented in Table 11.1.
Note that the first scenario described in Table 11.1 is the risk-free sce-
nario where a deposit of x dollars with the bookie results in a payoff of one
dollar no matter which horse wins. According to Arrow-Debreu theory, the
bet amount must be a weighted combination of the payoffs. If the probabil-
ity weights for each of the three horses winning are denoted as pne,pws,pbb,
then the following equations as given in matrix form must hold.
1 1 1
8
0
0
0
5
0
0
0
3
3
2
1














⋅










=














p
p
p
x
ne
ws
bb
174
RISK ARBITRAGE PAIRS
TABLE 11.1
Terms of the Bet.
Payoff from the Bets
Bet
NiceAndEasy WindSlicer
ButterBiscuit
Bet scenario
amount
wins
wins
wins
Risk-Free Scenario
x
1
1
1
Bet On NiceAndEasy
3
8
0
0
Bet on WindSlicer
2
0
5
0
Bet on ButterBiscuit
1
0
0
3

or specifically
pne + pws + pbb = x
pne = 3/8 = 0.375
pws = 2/5 = 0.4
pbb = 1/3 = 0.333
The value of x from the preceding equations is therefore pne + pws + pbb
= 1.108. So, if we deposit close to a dollar and 11 cents with the bookie, we
will get back a dollar. The loss for the bettor in this enterprise is therefore
100 × (0.108/1.108), which is approximately 9.7 percent. In other words, on
average the bookie gets to keep 10 cents on every dollar that is deposited as
stakes. Normalizing the probability weights to add up to one, we now have
Probability of NiceAndEasy winning = 0.375/1.108 = .338
Probability of WindSlicer winning
= 0.4/1.108 = .361
Probability of ButterBiscuit winning = 0.333/1.108 = .301
Thus, WindSlicer is favored to win the race, with ButterBiscuit being the
underdog.
Note that we started our example with the specification of the bets and
their odds and have now derived the probabilities from it. Are the probabil-
ities the true probabilities for the outcome of the race? Maybe, then again
maybe not. This is, however, where the bookie will allow the bet to be
made. In the case of the markets, unlike the example here, the price/stake
amount of a bet is decided by the auctioning process. The price, therefore,
represents the consenus opinion of the participants. In such situations it
may be argued that the risk neutral probabilities represent the consensus of
the market.
THE SINGLE-STEP MODEL
We are now ready to formulate the single-step model to calculate the prob-
abilities implied by the spread. It is, however, good to remind ourselves of
the implicit assumptions we make during the modeling process. First, put-
ting on a spread involves a short position and we need to borrow stock. At
times it may turn out that a particular stock is unavailable for borrow. How-
ever, for purposes of our model, we will assume that the stock is always
available to borrow. Additionally, we also assume that there are no liquid-
ity issues and that it is possible to put on a spread position in size at the
current spread level observed in the market. This would imply that the trans-
action costs if any are negligible and may be assumed to be zero.
The Market Implied Merger Probability
175

To construct our model, let us now go through the mechanics of a risk
arbitrage trade. Initially, a spread position is created. We do this by estab-
lishing a short position in the target and a long position in the bidder,
yielding a dollar value equal to the spread. The proceeds from the trades are
reinvested at the risk-free rate. Let us call this spread at time zero S0. Upon
successful completion of the deal, the spread would converge to zero. The
position is reversed for no additional cost at time T, and the reward earned
by the investor will be erT S0, with r being the interest rate. In case there is
some cash paid out for the target shares, the payoff will be erT S0 + cash.
However, if the deal ends in a failure, the spread will not converge to zero
as expected. Instead, it inflates to a value of, say, ST. The position will still
need to be reversed, and a cost equal to the spread at time T, ST, is incurred.
The net payoff in the event of deal failure is therefore erT S0 – ST. The dis-
cussion of the scenarios here is illustrated in a state diagram as shown in
Figure 11.1.
176
RISK ARBITRAGE PAIRS
FIGURE 11.1
Single-Step Model.
Current
Spread: S0
Payoff on
Success
ertS0+cash
Payoff on
Deal Break
erTS0−ST
πsuccess
πfailure

The state diagram in Figure 11.1 comes with a few caveats. Very often,
the fact that the deal is going to be unsuccessful is known much before the
time it would take for successful completion, in which case, treating both the
payoffs as if they are known at the same time would not be appropriate. For
our purposes, however, we choose to reflect this difference in timing in the
value of ST while keeping T a constant. Later on in the multistep model for-
mulation, we will eliminate the need to estimate ST. Therefore, keeping T the
same for both the success and failure scenarios does not affect the outcome
of the model.
Recall that the initial cost of setting up the trade was zero. By the no ar-
bitrage condition the expected payoff is also zero. Writing out the equations,
we have
(11.1)
psuccess + pfailure = 1
(11.2)
where psuccess and pfailure are the risk-neutral probabilities of successful merger
and failed merger, respectively. Solving the two equations, we have
(11.3)
Note here that in the derivation of the one-step model we apply the
Arrow-Debreu ideas to the spread. For the curious mind, the same results
may be obtained by applying the Arrow-Debreu ideas to the individual
stocks in question, also. The derivation of the formulas for the model using
the individual stocks is presented in the appendix.
In Equation 11.3 for failure probability, all the values are known or ob-
servable except for ST, the spread in the future if the deal happens to break.
The value for this spread is anybody’s guess. Unless a reasonable value for
the deal break spread is known, the one-step model as it stands is of not
much use. We deal with this issue in the multistep model.
THE MULTISTEP MODEL
The multistep model relates the changes in the risk-neutral probability to the
dynamics of the spread movement. In this case, it is crucial to have an esti-
mate of deal break probability on the eve of the announcement. If we are
able to assess the probability of successful merger on the eve of the an-
nouncement, the value may be updated periodically based on the spread dy-
namics. This eliminates the need to guess at the deal break spread and thus
mitigates the problem of the one-step model. We now proceed to describe
the model.
π failure
cash
cash
=
+
+
−
e
S
e
S
rT
rT
T
(
) / (
)
0
π
π
success
failure
cash
(
)
(
)
e
S
e
S
S
rT
rT
T
0
0
0
+
+
−
=
The Market Implied Merger Probability
177

Let t1 and t2 be points in the interval [0,T] and t2 > t1. We denote the
probabilities of failed merger at times t1 and t2 by,
and the
spreads by
, respectively. See Figure 11.2.
Applying the one-step model, we have
(11.4)
(11.5)
Dividing one by the other, we have
(11.6)
To get a better feel for what the equation signifies, let us consider the situa-
tion of a pure stock-for-stock deal without a cash component. Making the
cash to zero, the equation in this case reduces to
π
π
failure
failure
cash
cash
t
t
r t
t
t
r T
t
t
r T
t
e
S
e
S
e
1
2
2
1
1
1
2
2
/
(
) / (
)
(
)
(
)
(
)
=
+
+
−
−
−
−
−
π failure
cash
cash
t
r T
t
t
r T
t
T
e
S
e
S
2
2
2
2
=
+
+
−
−
−
(
)
(
)
(
) / (
)
π failure
cash
cash
t
r T
t
t
r T
t
T
e
S
e
S
1
1
1
1
=
+
+
−
−
−
(
)
(
)
(
) / (
)
S
S
t
t
1
2
,
π
π
t
failure
t
failure
1
2
,
178
RISK ARBITRAGE PAIRS
FIGURE 11.2
Multistep Model.
St1
Spread=0
0
T
ST
πt1success
πt1failure
πt2success
πt2failure
St2

(11.7)
Taking logarithms on both sides, we now have
(11.8)
Let us see how this equation may be interpreted. First, when t2 – t1 is a
small quantity, the above becomes a difference equation. The left-hand side
is the difference in the logarithms of the probabilities. The negative loga-
rithm of probabilities can be interpreted as a measure of information con-
tent. Therefore, the left-hand side may be interpreted as the change in
information content between the times t1 and t2. The right-hand side has a
term consisting of the difference in the logarithm of the spreads. This is, in
fact, the unrealized profit per target share. The other term on the right-hand
side represents the risk-free return. Therefore, the equation may be inter-
preted as saying that any return in excess of the risk-free rate is equal to the
change in the information content, that is, the reduction in the uncertainty
of deal break.
Once we have the initial probability value, that is,
, all the proba-
bilities in the interval [0,T] can be evaluated using the difference Equation
11.8. We have thus eliminated the requirement to make a guess at the spread
value in case of deal break. This is replaced with the assessment of the ini-
tial deal break probability. As a practical matter, the risk-free rate values in
Equations 11.7 and 11.8 are rather negligible. We can therefore set r = 0 in
our calculations.
π failure
0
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
π
π
failure
failure
t
t
r t
t
t
t
e
S
S
2
1
1
1
1
1
=
−
(
)
The Market Implied Merger Probability
179
LOGARITHMS AND INFORMATION THEORY
The interpretation of the negative logarithm of probabilities as the in-
formation content was originally proposed by Claude E. Shannon in
his groundbreaking article “A Mathematical Theory of Communica-
tion,” published in 1948.2 Shannon was then working at Bell Labora-
tories. The powerful ideas describing the ways to measure rates of
information flow very soon became a discipline in its own right called
information theory. As a matter of fact, the word bit (as in bits per sec-
ond) that is so commonly used today is attributed to Shannon.
2“A Mathematical Theory of Communication,’’ Bell System Technical Journal
27 (July and October 1948): 379–423; 623–656.

The initial deal break probability can be naively estimated using a num-
ber of robust statistical methods based on past data relating to deal an-
nouncements and successful completions. Alternately, an assessment of the
fundamentals of the two merging companies can be used to arrive at the deal
break probability. Yet another approach could be to base it simply on the in-
stantaneous reduction of the spread on deal announcement. The average of
the logarithm of the spread for the 10 days just prior to deal announcement
could be used as the logarithm of the spread corresponding to a failure prob-
ability of 1.
RECONCILING THEORY AND PRACTICE
To see how the theory bears out in practice, let us look at some implications
of the preceding model. According to the theory, the expectation is that the
spread will converge to zero in the case of successful completion of merger.
Alternately, we expect it blow up or widen in case the merger does not go
through. We present both examples and counterexamples. In cases where
the model might not hold, we also provide possible reasons as to why that
would be the case. All the examples presented are taken from the merger
boom period of the late 1990s.
Also, the key value in the theory relates to the logarithm of the spread.
If the logarithm of the spread goes down in a linear fashion, then the spread
goes down in an exponential fashion. As a matter of fact, in the case of
mergers with no glitches along the way, it is not unreasonable to expect the
logarithm of the spread to decrease in a linear fashion. We could therefore
expect the spread to exponentially approach zero as the merger date nears.
Now when the spread goes to zero, the logarithm of the spread goes to
negative infinity. In practice, we may assume a lower bound to the value of
the spread between the two stocks to be at least equal to or greater than the
bid-ask spread between them. At best, the spread could go to a penny. The
logarithm of the spread for a penny is –4.6. That would be about the lowest
value that we could expect for the logarithm of the spread.
With that said, let us look at some real-life deals. We start by looking at
some mergers where the spread behavior follows the model. Figure 11.3
shows examples where the theory holds. Figure 11.3a is a plot of the spread
for a successful merger. The bidder in this case was Newell Company, and
the target was Rubbermaid Corporation. The ratio for exchange was 0.7883.
The deal was announced on October 21, 1998, and completed March 24,
1999. Notice from the figure that it is conceivable that we could fit an ex-
ponential to the overall profile of the spread.
Figure 11.3b is a plot of the spread of an unsuccessful merger. The bid-
der was American Home Products (AHP), and the target was Monsanto
180
RISK ARBITRAGE PAIRS

Corp. (MTC). The exchange ratio was 1.15. The deal was announced June 1,
1998. It became obvious that the deal was a failed deal around October 13,
1998. The plot of the spread in the graph is for these dates. Notice that the
spread does not converge at all. This is indicative of the risk involved in this
particular merger. When it becomes obvious that the deal will not go
through, the spread in fact blows up.
We also present cases where the theory does not bear out. Figure 11.4a
is a plot of an inverted spread. The bidder in this case was Venetor Group
(Z). The target was Sports Authority (TSA). The exchange ratio was 0.8.
The deal was announced May 7, 1998, and it became apparent that the deal
was unsuccessful around September 10, 1998. Note that the spread in this
case takes on negative values. The logarithm of the spread in this case is
undefined. It is not possible to apply the theory here. Such a situation is
The Market Implied Merger Probability
181
FIGURE 11.3A
Successful Merger (NWL-RBD).
0
20
60
40
80
100
–0.2
0.2
Spread on Close
0.6
1.0
1.4
1.8
2.2
FIGURE 11.3B
Unsuccessful Merger (AHP-MTC).
10
30
50
70
90
0
2
Spread on Close
4
6
8
10
12
14
16

possible if there are not enough arbitrageurs participating in the merger. As
a consequence, the spread dynamics do not imply anything.
Figure 11.4b is a plot of an unconverged spread. The bidder in this case
was Berkshire Hathaway (whose chairman was the famous Warren Buffet).
The target was General Re, a reinsurance company. The deal was an-
nounced June 19, 1998, and completed December 21, 1998. It is interesting
to note that the spread on close was about $ 4.00; that is, the convergence
to zero did not happen. To see why that would be the case, note the fact that
Berkshire stocks were priced very high, and the exchange ratio was about
0.0035; that is, for every thousand shares of General Re we would need 3.5
shares of Berkshire to be perfectly hedged. This awkward exchange ratio is
hard to achieve given the average per-trade volume of General Re and Berk-
182
RISK ARBITRAGE PAIRS
FIGURE 11.4A
Inverted Spread (Z-TSA).
10
30
50
70
90
–2
–1
Spread on Close
0
1
2
FIGURE 11.4B
Unconverged Spread (BRK-GRN).
60
40
20
0
80
100
120
140
0
Spread on Close
4
16
8
12
20
24

shire. Thus, the liquidity of the stocks involved increases the execution risk
and caused the inefficiency.
We now apply the theory to the INTC–LEVL example discussed in
Chapter 10. Figures 11.5a and b are plots of the spread and the probability
implied by the spread as of the close. The initial probability is determined as
the percentage by which the spread narrows on deal announcement with re-
spect to the spread calculated on the 10-day average prices of the securities.
In this case it turns out to be close to 30 percent; that is, the spread narrowed
by about 70 percent on deal announcement. Note that the probabilities cal-
culated follow the spread values very closely. This results in a very noisy
picture. It is conceivable that the probabilities do not vary as much. It is
therefore useful to use some smoothing function on the spread before eval-
uating the implied probabilities. We will discuss this in greater detail in
Chapter 12.
The Market Implied Merger Probability
183
FIGURE 11.5A
Spread (INTC-LEVL).
0
20
60
40
80
100
120
0
Spread
1
2
3
4
5
FIGURE 11.5B
Probability of Deal Break (INTC-LEVL).
0
20
60
40
80
100
120
0.0
Probability
0.1
0.2
0.3

RISK MANAGEMENT
One of the important tasks in risk measurement is the estimation of VAR, an
acronym for value at risk.
VAR Measurement
Let us now detail what we mean by VAR measurement starting with the out-
come of the measurement process. The outcome is a statement as follows:
“Under usual market conditions, there is a 2.5-percent chance of losing X
dollars in one day given the current list of positions.” The value X is the value
at risk and is based on the current (day’s close) mark to market. The value of
X is typically based on the statistics of the daily market movement in the past
two to three years—that is, the distribution of price movements—and, more
importantly, on the correlation between the price movements of various as-
sets. The exercise is therefore to determine what the likely value of X is.
Also note that there is nothing magical about use of the 2.5-percent
value in the VAR statement. It is an artifact left from the cultural condi-
tioning of dealing with Gaussian distributions and represents two standard
deviations in the Gaussian case. That value could therefore be 1 percent or
any number that one fancies.
Another key aspect of the preceding statement is the use of the phrase,
“usual market conditions.” This is because the measurement approach that
works under usual market conditions is not sound under extreme market
conditions. This is because the correlations that may be considered as rela-
tively stable under usual market conditions become erratic under extreme
market conditions causing the VAR approach to break down.
Applying the same reasoning based on the correlation between asset
prices, it is easy to deduce that commonly applicable methods to measure the
VAR on a portfolio may not be used in the case of risk arbitrage. The an-
nouncement of the deal causes a qualitative shift in the way the two compa-
nies are viewed in the marketplace. The historical correlation between them
is no longer relevant. The market dynamic now also reflects the possibility
of merger between the two companies and there is an increased level of cor-
relation between the returns of the bidder and target stocks. Therefore, any
VAR methodology that relies on long-term historical correlation is rendered
inappropriate.
Furthermore, use of the historical correlation could potentially inflate
the VAR numbers, increasing risk capital requirements, resulting in an un-
realistic increased cost of doing business. This leads us to look for reason-
able ways to evaluate the value at risk involved in risk arbitrage trades.
The risk arbitrage trade at hand can be viewed in two ways. On event
of deal failure, it is equivalent to holding two separate securities, and tradi-
184
RISK ARBITRAGE PAIRS

tional VAR methodologies will apply. However, when the deal is on, the risk
is mostly due to the spread volatility, and the value at risk is best obtained
by measuring the spread volatility. Thus, based on the view we choose to
adopt, we now have two VAR values. We now reconcile between the two
views and arrive at a final VAR number by weighing each scenario. Fortu-
nately for us, the consensus probabilities of deal success and failure provide
us with a ready mechanism by which to weigh the two views.
Putting things more precisely, each of the two views may be associated
with a return distribution describing the probability of return of the trade in
the next time period. The overall probability distribution is then a weighted
sum of the two distributions, the weights corresponding to the probability
of deal success and deal failure, respectively. Distributions that are con-
structed as a weighted sum of other distributions are called mixed density
distributions.
To better understand the model, let us consider the process of drawing
a sample from a mixture distribution. This is actually a two-step process. In
the first step, we randomly choose the distribution from the available set of
distributions. The choice is guided by the probability weights assigned to
each distribution in the set. In the next step, we draw a random sample from
the chosen distribution.
Applying the mixture model to our situation, the probability of an out-
come x dollars or lower is given by the distribution function shown in Equa-
tion 11.9
(11.9)
where Φspread is the distribution of spread returns, and ΦstockPortfolio is the dis-
tribution of the returns assuming that there is no deal. The failure and suc-
cess probabilities serve as weights. Thus, given a value of x dollars, we can
find the probability that the returns will be less than or equal to x using the
above formula.
Note that VAR value is that value of x that results in the probability
value of 2.5 percent in Equation 11.9. Additionally, the distribution function
like every other distribution function is a nondecreasing function. As a con-
sequence, the VAR value may be deduced by applying a standard binary
search method. Thus, knowledge of the consensus probability estimates of
deal success and failure may be used to calculate the VAR in risk arbitrage
trades.
Event Risk Management
Oftentimes in risk arbitrage, the outcome of merger success or deal break
may hinge on a single event like the shareholders’ vote or a court decision.
F x
x
x
( )
( )
( )
=
+
π
π
success
spread
failure
stockPortfolio
Φ
Φ
The Market Implied Merger Probability
185

The arbitrageur may find the reward adequate but the risk too high. In such
situations, the arbitrageur can protect himself against a widening spread
through the use of options.
Typically, the target stock experiences higher volatility relative to the
bidder stock. The common strategy under these circumstances is to pur-
chase a put on the target stock, thus protecting against a steep drop in the
price of the target. While the price paid to enter into the hedge eats away at
some of the profit in the trades, the risk due to the put purchase is a lot
lower.
It may also be that the deal poses a high degree of risk for some time.
Once the event resolves itself favorably, the risk of deal break diminishes
substantially. The timing, strike, and expiration of the put used will there-
fore depend on the appetite for risk and the degree of risk aversion of the ar-
bitrageur.
It must therefore be noted that while at the surface the risk arbitrage
process seems cut and dried, there is still a substantial amount of decision
making and judgment calls that are left to the discretion of the arbitrageur.
SUMMARY
The risk neutral probability of merger is the probability implied by the
observed spread between the bidder and target firms.
It is similar to the implied volatility parameter for options.
The evolution of the risk neutral probability of merger can be related to
the spread dynamics.
It is useful in the design of more appropriate value at risk measures.
FURTHER READING MATERIAL
Risk-Neutral Probability
Jarrow, R. and S. Turnbull Derivative Securities, (Cincinnati, Ohio: 2nd Edition.
South Western Publishing, 2000).
186
RISK ARBITRAGE PAIRS

APPENDIX
Notation
Price of security A on the eve of merger announcement
Price of security B on the eve of merger announcement
Price of combined entity at time T
Price of security A in case of deal break at time T
Price of security B in case of deal break at time T
psuccess
Probability of successful merger
pfailure
Probability of deal break
g
Ratio
We now construct Table 11.2 similar to Table 11.1.
TABLE 11.2
Investment
Initial
Payoff (Price at Time T)
Scenario
Price
Merger Successful
Merger Failed
Risk-Free
e–rT
1
1
Buy Stock A
Buy Stock B
The Arrow-Debreu equations that need to be satisfied written in matrix
form is as follows:
Solving for the values of
and normalizing so that they add
up to 1, we have
π
γ
γ
failure
cash
cash
=
−
+
−
+
[
(
)
] / [(
)
]
e
p
p
p
p
rT
A
B
T
A
T
B
0
0
′
′
π
π
success
failure
 and
1
1
0
0
p
p
p
p
e
p
p
T
AB
T
A
T
AB
T
B
rT
A
B
+










′
′





=










−
cash
success
failure
γ
π
π
γ pT
B
pT
AB + cash
γ pB
0
pT
A
pT
AB
pA
0
pT
B
pT
A
pT
AB
pB
0
pA
0
The Market Implied Merger Probability
187

Applying the fact that
We have
.
π failure
cash
cash
=
+
+
(
) / (
)
e
S
S
rT
T
0
S
p
p
S
p
p
A
B
T
T
A
T
B
0
0
0
=
−
=
−
γ
γ
188
RISK ARBITRAGE PAIRS
