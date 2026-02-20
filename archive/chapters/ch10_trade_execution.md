# Chapter 10: Trade Execution

**Part 3: Risk Arbitrage Pairs**

*Pages 164-183*

---

151
INTRODUCTION
There is an oft-quoted maxim, “Concentrate on what you do best and dele-
gate the rest.” Going with this idea, the general preference of the arbitrageur
is to concentrate on deal analysis and delegate trade execution to a broker.
The execution in this case is fairly involved, as the trades need to be done on
a paired basis. Not only must the broker ensure that the positions in both the
stocks satisfy the particular exchange ratio, but he or she also needs to en-
sure that the fill prices on the stocks capture the specified spread. Thus, at
all times the broker needs to ensure that the ratio and spread constraints are
satisfied. Given that the execution is fairly involved, there are only a select
number of brokers who accept orders to be executed on a paired basis. In
any case, there is now a need to specify the order unambiguously to a bro-
ker. We will discuss the unambiguous specification of a paired transaction
in this chapter. There is also a need to verify that the order was executed to
satisfaction. We will also discuss issues pertaining to execution quality and
the criteria that could be used to measure it.
Next, we address trade executions in fixed value exchange transactions.
Recall that in such transactions, the exchange ratio is gradually revealed as
the pricing period unfolds, and the exact exchange ratio is known only at the
end of the pricing period. This seems to carry with it the implication that the
spread position can be put on only after the end of the pricing period and
not any time before that. However, that need not be the case. It is possible
to put on a spread position during the pricing period and still manage to be
perfectly hedged. We will discuss how that can be accomplished.
Also note that we expect to enter into a short position of considerable
size on the bidder stock when putting on the spread; that is, we need to ex-
ecute a short sale on the bidder stock. A short sale is the sale of stock that the
seller does not own but is committed to repurchasing eventually. The New
York Stock Exchange and the NASDAQ stock market require that any short
sale must occur when the price is rising; that is, on an uptick. Therefore,
CHAPTER10
Trade Execution

there are fewer opportunities to execute a short sale making it relatively
harder to short a stock. In fact, the uptick rule is meant to curb the impact
of attempts by short sellers to drive a stock’s price down through aggressive
selling. We will conclude this chapter with a few remarks on short selling.
SPECIFYING THE ORDER
The first step to the successful execution of an intended trade is unambigu-
ous specification. In the case of a single stock execution, the order must at a
minimum specify clearly the ticker, the trade direction, and the trade quan-
tity. This is essentially what is known as the simple market order. Additional
constraints related to the price at which the trade may be executed are added
to this basic instruction and specified in what is well known as limit orders
or stop orders.
In the case of a paired transaction, we need to specify the bidder and tar-
get tickers, and the trade direction and trade quantity for each of them. The
other constraints specified include the spread to be captured between the
152
RISK ARBITRAGE PAIRS

stocks and the ratio of the bidder to target shares. As in the case of a single
order, it is also possible to get a partial fill in a paired execution. In this case,
the entire specified quantity is not filled. However, the quantity of completed
shares of the bidder and the target are expected to satisfy the ratio con-
straint, and the prices of the fills must be such that the calculated spread is
greater than or less than the specified value as the case may be. Therefore,
the two important constraints that distinguish a paired transaction from a
single stock transaction are the ratio and spread constraints.
We discuss here the specification of the details of a paired transaction.
An arbitrageur specifies an order to the broker by providing the following
information.
Bidder and Target Tickers
To execute an order, we would have to know the ticker symbols of the
stocks involved.
Action
This is to signal the arbitrageur’s intention. The arbitrageur can either put
on or unwind the spread position. Notice that this implicitly sets the direc-
tion for trading the bidder and target stocks. Put on implies that the broker
is required to sell the bidder stock and buy the target stock. Unwind refers
to the reversal of a spread position; that is, buy the bidder stock and sell the
target stock.
Ratio and Cash Amount
The ratio and the cash amount are part of the calculation formula used to
calculate the achieved spread. We repeat the formula here for convenience.
achieved spread = price paid for bidder stock × ratio +
(10.1)
+ cash amount – price paid for target
The Spread Value
The specification of the spread value by the arbitrageur is similar to the limit
order for a single stock. The broker should aim to match or beat the speci-
fied spread value. Now when the spread is put on, the arbitrageur would like
for the spread to be as wide as possible. In this case, the broker should aim
to achieve a spread greater than the specified value. The situation is reversed
when we unwind the spread. Here, a low value for the achieved spread is
good, and the broker should aim to get as low a spread as possible on the
execution.
Trade Execution
153

Target Stock Quantity
This piece of information in the specification is rather straightforward. Im-
plicit in the target quantity specified is also the share quantity of the bidder
stock. The bidder stock quantity may be calculated using the formula
bidder quantity = ratio × target stock quantity
(10.2)
Short Sale Indicator
The short sale indicator can take values yes or no. Putting on a spread posi-
tion involves selling the bidder stock and buying the target stock. However,
if we do not own any of the bidder stock already, the only way we can put
on the spread is by selling the bidder stock short. Since this requires a short
sale, we would expect the short sale indicator to be set to yes. Similarly,
unwinding the spread involves covering the short position in the bidder with
a purchase of bidder stock and selling the target stocks that we already own.
This does not require a short sale, and we may expect the short sale indica-
tor to be set to no.
In fact, we could even go so far as to say that typically, we can expect
this flag to be set to yes when we put on the spread and to no when we un-
wind the spread. However, on occasion the arbitrageur may not have a
spread position corresponding to a particular merger in his or her portfolio.
Additionally, he or she may also happen to take the view that the merger is
unlikely to happen and may expect the spread to diverge. To participate in
such moves, the unwind order is placed first before the order to put on the
spread. This is sometimes termed as chinesing the spread. The unwinding
in these situations involves the sale of target shares without a prior position
and would therefore be accompanied with a short sell indicator of yes.
We illustrate the order specification with an example.
Example
Bidder ticker
= HWP (Hewlett Packard Company)
Target ticker
= CPQ (Compaq Computers Corporation)
Action
= put on
Ratio
= 0.6325
Cash amount
= 0.0
Spread value
= $2.30
Target stock quantity = 10,000
Short sell indicator
= yes
Let us see what this order means. The action is to put on the spread. That
means we sell the bidder stock (Hewlett Packard) and buy the target stock
(Compaq). Also, the short sell indicator is a yes. Therefore, the sale of the bid-
der stock (Hewlett Packard) has to be a short sale. Now that we have fixed
154
RISK ARBITRAGE PAIRS

the direction of trading for the two stocks, let us determine the specified
quantities. The quantity of the target stock (Compaq) to be bought is speci-
fied as 10,000. The bidder quantity, however, is not specified. We deduce the
bidder quantity from the target share quantity and the exchange ratio using
the formula given. In this case, it is 10,000 × 0.6325 = 6325 shares. There-
fore, this is an order to buy 10,000 shares of CPQ and sell short 6,325 shares
of HWP. Are there any additional constraints? The answer is yes, and it is
specified in terms of the spread value. The spread measured on the fill prices
of the two stocks must be greater than or equal to the specified spread value
of $2.30. This spread in this case may be measured using the formula
0.6325 × price(HWP) + cash amount – price(CPQ) >= $2.30
Thus, the order unambiguously specifies the tickers, the trade direction,
trade quantity, the spread constraint, and the ratio constraint that are to be
satisfied.
VERIFYING THE EXECUTION
The paired execution order as specified to the broker is usually for a con-
siderable size in terms of the number of shares involved. Given the large po-
sition sizes and the fact that this is a paired transaction, the order is worked
by the broker in a series of executions. This is done on a best-effort basis.
The broker then delivers to the arbitrageur a list of executions for both the
stocks. It is now up to the arbitrageur to evaluate the quality of execution.
The quality of executions may be measured two ways, speed and effi-
cacy. In situations when there is news in the market and quick action is re-
quired, execution speed is of utmost importance and may very well be the
criterion upon which the execution quality is measured. However, in most
other situations the arbitrageur is interested in capturing as high a spread as
possible when putting on the spread and unwinding at as low a spread as
possible. In such cases, the execution efficacy, characterized by how well the
executions measure up to the specified spread value, is more important.
While one would ideally want to be able to capture as high a spread as pos-
sible in the shortest possible time, it is conceivable that a quick execution
could mean that one gives up on efficacy, causing a trade-off between the
two criteria for measurement of execution quality.
We now look at issues related to measuring execution efficacy. Of
course, in the course of the discussion we will see how it affects execution
speed. To measure efficacy, one can attempt to pair up the executions and
check to see if each paired execution satisfies the spread constraint, how
many missed the specified spread value, and by how much. A ratio of the
dollar value of the hits versus the misses could very well be the measure of
execution efficacy. Another option is to compare the specified spread value
Trade Execution
155

1Since these trades are all done to fill the same order, we can expect the trade direc-
tion to be uniform across all executions for a given ticker.
2For an example, see Umesh Vazirani, “Rapid Mixing Markov Chains,” Proceedings
of the Symposia in Applied Mathematics, Vol. 44, 1991, pp. 99–121.
against the average achieved spread calculated using the execution prices of
the two stocks. We could then use the difference as a measure of execution
efficiency. The question therefore is, which measurement approach do we
choose? We recommend going with the second method; that is, the one
based on the average execution prices. We will justify our recommendation
by demonstrating that the first idea of pairing up executions to judge effi-
cacy is a process fraught with inconsistencies. To do just that, let us go
through the exercise of pairing the executions. This exercise in addition to
proving our point also provides insight into how we may characterize ag-
gressive and conservative trading.
Let us start with the pairing process. The input to the pairing exercise is
the list of executions. Each execution is characterized by the stock ticker, the
direction of execution (long or short),1 the fill price, and the fill quantity.
The executions may therefore be partitioned into two sets based on the stock
ticker. The idea is to pair the executions of one ticker against the executions
of the other ticker such that the spread and ratio constraints are met. We for-
mulate the trade pairing exercise as a network flow problem.
156
RISK ARBITRAGE PAIRS
HISTORY
One of the important subject areas of the latter part of the twentieth
century that has found successful application in a multitude of situa-
tions has been the study of network flows. The subject area was pio-
neered by Ford and Fulkerson. In their seminal paper published in
1956, they framed the network flow problem as an integer linear pro-
gram. Besides detailing an algorithm to solve for the optimal way to
route the flow across a network, they also provided a novel interpre-
tation of the dual of the network flow linear program, now famously
known as the max flow–min cut theorem.
Since then, network flows have found application in a wide vari-
ety of situations. Of relevance to finance, a subclass of the general
max–flow problem, known as matching, has found application in
game theory and to the theory of auctioning. Other applications of net-
work flows range from something as practical as logistic planning to
something as abstract as theorem proving,2 making this a fascinating
subject area for study in its own right.

As a necessary preprocessing step, we evaluate the equivalent target
share quantities for the fill quantities on the bidder side trades. This is ac-
complished by dividing the bidder fill quantities by the exchange ratio. These
are the share quantities that will be used in the modeling exercise. The net-
work flow problem can now be represented in a pictorial fashion.
Every execution is represented as a node. We pick a node from each of
the two sets (bidder trades and target trades) and determine if the fill prices
on the two executions satisfy the spread constraint. If satisfied, we draw an
edge or line between the two nodes or executions and assign a weight or ca-
pacity to it based on the number of shares that can be matched along that
edge. Thus, each edge represents a potential way to pair the executions. We
wish to match as many shares of the bidder as we possibly can with the tar-
get shares. The edges and the nodes form a network called a bipartite graph
in graph-theory parlance, and the pairing problem is equivalent to maxi-
mizing the flow on this bipartite network. The idea becomes clearer with the
following example:
Example
Consider an order specification with the following data:
Exchange ratio = 1.0
Cash amount = 0.0
Spread value specified = $1.00
Action = put on
Now, since we are putting on a spread, we sell the bidder and buy the tar-
get. The spread constraint is therefore met when the calculated spread is
greater than the specified value of $1. The executions list for the bidder and
target stocks when putting on the spread position is listed in Table 10.1.
The pairing problem can now be posed as a max-flow problem on the
network shown in Figure 10.1.
Trade Execution
157
TABLE 10.1
Execution List.
Bidder List
Target List
Ratio
Adjusted
Label
Quantity
Fill Price
Quantity
Label
Quantity
Fill Price
B1
100
19.0
100
T1
50
19.0
B2
100
19.5
100
T2
150
18.5
B3
100
20.0
100
T3
150
18.0

3The linear programming formulation here is different from the conventional linear
programming representation of the max-flow problem. The interpretation of the
dual in this case is a minimum weighted set cover problem. However, since this is not
germane to the discussion, we will not pursue this in detail.
Note that in Figure 10.1 we have explicitly shown the source and the
sink to identify the direction of flow, which should be from the source to the
sink. Each node represents an execution, and the details of the execution are
listed for each node. The maximum capacity of each edge is not shown in the
picture but is actually the smaller of share quantities of the nodes on either
end of the edge. The pairing problem is now equivalent to maximizing the
flow on this bipartite network. The linear programming formulation3 may
be written as
Maximize x1 + x2 + x3 + x4 + x5 + x6
sub:
x1 ≤100
(1)
x2 + x3 ≤100
(2)
x4 + x5 + x6 ≤100
(3)
x4 ≤100
(4)
x2 + x5 ≤150
(5)
x1 + x3 + x6 ≤150
(6)
158
RISK ARBITRAGE PAIRS
FIGURE 10.1
The Max-Flow Formulation.
100 at
$19.0
100 at
$19.5
100 at
$20.0
Source
50 at
$19.0
150 at
$18.5
150 at
$18.0
Sink
x1
x3
x6
x5
x2
x4
Bidder Trades
Target Trades

x1 ≤100
(7)
x2 ≤100
(8)
x3 ≤100
(9)
x4 ≤100
(10)
x5 ≤100
(11)
x6 ≤100
(12)
x1,x2, . . . , x6 ≥0
Let us examine the formulation shown here. The objective in the linear
program is the sum of the flows across all the edges, and we are right-
fully looking to maximize this quantity. Constraints 1–3 state that the total
outflow from a bidder node must not be greater than the share quantity of
that node. Likewise, constraints 4–6 ensure that the inflow into a target
node must not be greater than the share quantity of the node. The con-
straints 7–12 fix the maximum capacity of every edge. Thus, maximizing
the flow along this bipartite network leads us to a solution for our pairing
problem.
The solution approach to the general max-flow problem has been well
researched and a number of algorithms have been proposed to solve it. Also,
the pairing problem we address has a special structure. On account of this,
the solution method that would work for us is fairly straightforward. A de-
tailed description of both the general method and one tailored to our prob-
lem can be found in the appendix. The important point, however, is that the
modeling process and the solution method provide us with some insights
into the nature of the pairing problem itself.
In fact, the solution approach reveals that the answer to the pairing
problem is not unique, and it is possible to have a number of optimal paring
configurations for a given set of executions. Looking at Figure 10.2 we can
see that there are at least three possible configurations for the given set of ex-
ecutions in Table 10.1, begging the question as to which configuration we
should use to measure execution efficiency. It is now easy to appreciate the
futility of measuring efficiency by way of pairing. Note, however, that the
average achieved spread is a constant value regardless of the pairing config-
uration. We therefore contend that it is this measure that should form the
basis for verifying executions.
There is a flip side to looking at just the average spread. The broker may
trade away the edge gained on an earlier execution, of course ensuring that
the average spread criteria is met. To see what we mean, consider the situa-
tion with a target spread of $1.00 where the broker has completed about
half of the whole order, achieving a spread of $1.05. To satisfy the average
criterion, the broker needs to achieve a spread of just $0.95 on the remain-
ing half, which may not be what was intended by the arbitrageur.
Trade Execution
159

In conclusion, it would help to indicate exactly what the evaluation cri-
terion would be to the broker. This will hopefully ensure that the execution
was completed as intended. The possibilities are
1. Conservative trading. Ensure that there is at least one way to pair the
trade list such that each pair satisfies the spread criterion.
2. Aggressive trading. Ensure that the average spread achieved is the same
as or better than the specified spread value and therefore to the extent
possible the speed of execution matters.
160
RISK ARBITRAGE PAIRS
FIGURE 10.2
Redundant Matchings.
100 at
$19.0
100 at
$19.5
100 at
$20.0
50 at
$19.0
150 at
$18.5
150 at
$18.0
100
50
Configuration A:
excess 50 shares of target at $18.5
Configuration B:
excess 50 shares of target at $19.0
Configuration C:
excess 50 shares of target at $18.0
100
50
Bidder Trades
Target Trades
100 at
$19.0
100 at
$19.5
100 at
$20.0
50 at
$19.0
150 at
$18.5
150 at
$18.0
100
50
100
50
Bidder Trades
Target Trades
100 at
$19.0
100 at
$19.5
100 at
$20.0
50 at
$19.0
150 at
$18.5
150 at
$18.0
100
50
100
50
Bidder Trades
Target Trades

EXECUTION DURING THE PRICING PERIOD
In this section, we focus on trading in the context of fixed value exchange
transactions. In such transactions, the exchange ratio is determined based on
the stock price of the acquiring firm during the pricing period and is gradu-
ally revealed as the pricing period unfolds. Since knowledge of the exchange
ratio is important to executing a paired transaction, this would imply that
we can trade only at the end of the pricing period.
However, in some cases, this strict constraint may not be ideal for trad-
ing. To appreciate the fact, let us consider the situation wherein the end of
the pricing period is very close to the shareholders’ vote, or even worse, the
end of the period is well past the shareholders’ vote (these situations are not
uncommon in real life). In such situations, the time interval between the end
of the pricing period and the date of deal completion is rather short, leav-
ing very little time to put on a position of substantial size. To further com-
pound the situation, one has to deal with the prospect of rapidly narrowing
spreads.
Given this, the arbitrageur would prefer to not have to wait until the end
of the pricing period to put on a spread position. Therefore, even though the
exchange ratio is not known exactly, the arbitrageur would want to begin
trading before the end of the pricing period but trade in a way that leaves
him or her perfectly hedged (meet the ratio constraints on the pair) eventu-
ally. In this section, we will discuss an approach where we trade during the
pricing period and still manage to satisfy the ratio constraint at the end of
the period.
Consider the case where the exchange ratio is computed on a fixed
value of the target stock pT and the average closing price of the bidder
stock in the pricing period. Let the closing prices of the bidder stock be
p1,p2, . . . ,pn. starting from day 1 to day n, the last day in the pricing pe-
riod. Now, according to the terms of the fixed value exchange transac-
tions, the ratio (number of bidder stock exchanged for one target stock) is
given as
(10.3)
This is the fixed value of target stock divided by the average of the closing
prices of the bidder stock in the pricing period. The reciprocal of the ex-
change ratio r is therefore
(10.4)
1
1
1
2
r
n
p
p
p
p
p
p
T
T
n
T
=
+
+ … +




r
np
p
p
p
T
n
=
+
+
+
1
2
...
Trade Execution
161

Interpreting Equation 10.4, the reciprocal of the exchange ratio is an av-
erage of the reciprocals of the realized exchange ratio in the pricing period.
We will exploit this idea in our approach to trade during the pricing
period. If we decide to put on a total spread position consisting of nB
shares of the acquirer, the number of shares of the target nT to be bought
is given as
(10.5)
(10.6)
We can write this as
(10.7)
where
(10.8)
In other words, the formula tells us the amount of target shares to buy
on a daily basis for a fixed number of bidder shares such that we would be
fully hedged at the end of the pricing period. We can mimic this equation
during execution by shorting
shares of the acquirer and buying
shares of the target on the (i + 1)th day. At the end of the pricing
period plus one more day, we will be perfectly hedged. Alternately, we could
start by holding a naked short position on the bidder stock and buy the cor-
responding number of target stock on each day in the pricing period. Of
course, the captured spread would vary depending on the timing of trades of
the bidder stock.
There is a small caveat in all of this, though. Recall from the introduc-
tory chapter that the dollar profit is calculated on a per-target-share basis.
However, the total number of target shares that we buy in this case is known
only at the end of the pricing period. Thus, it would be reasonable to say
that we would know our position size (in target share terms) and expected
profits only at the end of the pricing period. Hence, by trading in this fash-
ion we will have replaced our uncertainty on the ratio by the uncertainty on
the position size/profits.
n
n
p
p
B
i
T
×
n
n
B
n
n p
np
i
n
i
T
B
i
T
=
=
…
,
,
,
1
n
n
n
n
T
T
T
n
T
=
+
+ … +
1
2
n
n
n
p
p
p
p
p
p
T
B
T
T
n
T
=
+
+ … +




1
2
n
n
r
T
B
=
162
RISK ARBITRAGE PAIRS

Example
Days in pricing period n
= 20
Fixed value of target stock Pr = $60
Closing price of bidder stock
on ith day, pt
= $80.5
Total shares of bidder
to short nB
= 100,000
Shares of bidder to short for
the next day
=
= 100,000/20 = 5000
Shares of target to buy for
the next day
=
= 5000 × (80.5/60.0) = 6708
Bounds on the Position Size
It was noted in the last section that when trading during the pricing period,
an arbitrageur has to be willing to replace the uncertainty in exchange ratio
with an uncertainty in position. However, there is still an interest in evalu-
ating some bounds on the position size of the target shares. In this section,
we derive some bounds on the ratio and show how it can be converted to
bounds on the position size.
To see how we can estimate bounds on the ratio, consider the fact that
the average of the closing prices of the stock is always between the maxi-
mum and the minimum prices. Thus, a very simple bound could be based on
that. If we assume a log-normal process for the price movement of the bid-
der stock, that is, the logarithm of the prices executes a Brownian motion,
the probability distribution for the maximum of a Brownian motion in time
t is given as
(10.9)
where s in the equation is the volatility of the Brownian motion and Φ is the
cumulative density function of the normal distribution. The formula repre-
sents the probability that the Brownian motion will have a maximum value
less than or equal to x in the time duration t. By symmetry we can expect the
distribution of the minimum to be a flipped version of distribution of the
maximum for values less than 0. A plot of the distribution functions for the
maximum and minimum is shown in Figure 10.3.
Reading the graph, one can say that the maximum value of the  Brownian
motion is less than the standardized value of 2.0 with 95-percent accuracy,
F
x
t
x
max
,
=



−
≥
2
1
0
φ
σ
n
n
p
p
B
i
T
×
n
n
B
Trade Execution
163

the standardized value being
. Thus, we can say with 95-percent con-
fidence that the average value of the Brownian motion will be between
.
We now combine the preceding information with the fact that the mean
of a sample is definitely lower than the maximum of the sample. The maxi-
mum can now be used as an upper bound for the mean. In a similar manner,
the minimum serves as a lower bound for the ratio. The bounds on the ratio
can quickly be translated into bounds for the target share quantity by mul-
tiplying the ratio bounds with the Bidder shares quantity. Thus, an estimate
of the maximum and minimum price during the pricing period may be used
to calculate the bounds on the exchange ratio.
We, however, believe that we could obtain a tighter bound than the one
just shown. To see that, let us consider the average of n numbers x1,x2,...,xn.
Now let the upper bounds for each of the numbers be b1,b2,...,bn. Then
(10.10)
x
x
x
n
b
b
b
n
n
n
1
2
1
2
+
+ … +
≤
+
+ … +
x
t
x
= −2σ
 and
x
t
σ
164
RISK ARBITRAGE PAIRS
FIGURE 10.3
Distribution of the Max and Min of Brownian Motion.
–3
–2
–1
0
1
2
3
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
0.9
1.0
Cummulative Probability
Standardized Variable
Distribution of Maximum
Distribution of Minimum

Saying this in words, the upper bound for the average is the average of
the upper bounds. It is easy to see that the same argument is also true for
lower bounds. Exploiting this idea, we compute the bounds on the maxi-
mum and minimum for each day in the pricing period and use the average
of the bounds as the bound for the average. This is illustrated in the follow-
ing example.
Example
Consider the bidder stock selling at $80, 15 days into the pricing period con-
sisting of a total of 20 days. The realized average price in the 15 days for the
bidder stock is $79. The volatility of the bidder stock on an annualized basis
is 32 vol. The value of a target share is fixed at $60. We plan on shorting
100,000 bidder shares. So, what are the bounds on the number of target
shares that we would end up holding in the end?
Step 1: List the given information.
The daily volatility
= 2.01%
Number of days to end of pricing period, N = 5 days
Current average price avgc
= $ 79
Current closing price pclose
= $80
Total days in pricing period, T
= 20 days
Fixed value of target stock ptgt
= 60.0
Number of bidder shares nB
= 100,000 shares
Step 2: We now compute the individual bounds in Table 10.2.
TABLE 10.2
Bounds on Size of Target Position.
Log of
Log of
Price
Price
Scaling
Incremental
Upper
Lower
Upper
Lower
Days
Value
Bound
Bound
Bound
Bound
Bound
n
elog(UpBound)
elog(lowBound)
1
1.000
0.0402
4.4222
4.3418
83.2815
76.8478
2
1.414
0.0569
4.4389
4.3252
84.6798
75.5788
3
1.732
0.0696
4.4517
4.3124
85.7687
74.6192
4
2.000
0.0804
4.4624
4.3016
86.6976
73.8198
5
2.236
0.0899
4.4719
4.2921
87.5243
74.7976
−2σ
n
+2σ
n
log pclose
(
)
log pclose
(
)
2σ
n
n
σ = 32
252
Trade Execution
165

Step 3: Calculations
The average price upper bound for the five days, upperAvg = 85.5904
The average price lower bound for the five days, lowerAvg = 74.7976
The final price upper bound,
The final price lower bound,
Upper bound on number of target shares
= 134413 shares (with 95% confidence)
Lower bound on number of target shares
= 129,917 shares (with 95% confidence)
Note that in the preceding example, a volatility assumption is made for
the bidder stock. Therefore, a realistic value for the volatility leads to good
estimates. A reasonable approach to determining the volatility to use is to
look at the implied volatility of the options on the bidder stock and choose
the volatility corresponding to the contract with the most appropriate strike
and expiration.
SHORT SELLING
As discussed in the introduction, the uptick rule makes it harder to short the
stock. Until some time ago, a trading technique called married puts allowed
the traders to sidestep the rules that prevented short sales when a stock’s
price was falling steadily. The strategy involved the following steps. First,
buy a deep-in-the-money put with the closest maturity date. Then, tender for
=
×
100000
74 7976
60 0
.
.
= n
p
p
B
tgt
lower
=
×
100000
80 6476
60 0
.
.
= n
p
p
B
tgt
upper
p
T
N avg
N lowerAvg
T
c
lower =
−
+
=
(
)
.
.
74 7976
p
T
N avg
N upperAvg
T
c
upper =
−
+
=
(
)
.
.
80 6476
166
RISK ARBITRAGE PAIRS

the shares. Now we are theoretically long the stock and can therefore sell it
without waiting for the uptick. This loophole has, however, been detected
and is now disallowed by the SEC.
In another approach to circumvent the uptick rule, one may also enter
into a stock swap, receiving the acquirer’s stock in exchange for cash. Now
we are long the stock and can therefore sell the stock without the uptick rule
restriction. To settle, we buy the acquirer’s stock in the market and return it
or pay the stock returns. In turn, we would receive LIBOR with a haircut.
Notice that this is similar to short selling except that we pay a premium for
the stock.
SUMMARY
The arbitrageur normally executes the paired transaction through a
broker.
Verifying the executions by pairing them is an approach fraught with in-
consistencies. It makes sense for the arbitrageur to insist on a firm aver-
age spread or better.
It is possible to put on a spread position during the pricing period and
be perfectly hedged. In such situations, however, the exact position size
of the target stock is gradually revealed.
Putting on a spread position typically involves a short sale and must be
executed in accordance with the uptick rule.
FURTHER READING MATERIAL
On Linear Programming and Network Flows
Chavatal, Vasek. Linear Programming. (New York: Freeman, 1983).
Trade Execution
167

APPENDIX
DINIC’S ALGORITHM FOR MAXIMUM FLOW IN
A NETWORK
In this section, we describe Dininc’s algorithm for maximum flow on a net-
work. The following are some additional concepts used in the description of
the algorithm.
Blocking Flow
A flow on a network is a blocking flow if every path from source to sink
contains a saturated edge (edge with full capacity flow through it). An ex-
ample of a blocking flow is shown in Figure 10.4. Also note that the flow is
not maximum. The optimal flow is shown in Figure 10.4.
Residual Graph
Associated with every feasible flow through the network is a weighted di-
graph called the residual graph. This is constructed in the following manner.
Let C be the capacity of the edge connecting vertices A and B. Let F be the
flow from A to B. The residual graph has a directed edge from A to B with
capacity C – F and another from B to A with capacity F. All edges with zero
capacity are removed from the graph thus constructed. The resultant graph
is the residual graph. An example of the residual graph corresponding to the
problem and the blocking flow is shown in Figure 10.4.
Flow Augmenting Paths
A flow augmenting path is a path on the residual graph from source to sink.
The maximum flow that can be sent through this path is limited by capacity
of the edges in the path. It is equal to the smallest capacity of an edge along
the path.
Dinic’s Algorithm
The steps in Dinic’s Algorithm are as follows:
1. Find a blocking flow for a given network.
2. Construct the residual graph corresponding to the current flow.
3. Find the shortest length augmenting path on the residual graph. (The
length of the path is equal to the number of edges in it.) If such a path
does not exist, then the current flow is the maximum flow.
4. If such a path exists, then augment the flow along the path. (Make the
corrections to the flow graph and the residual graph.) Go to Step 3.
168
RISK ARBITRAGE PAIRS

Trade Execution
169
FIGURE 10.4
Max-Flow Algorithm.
3
units
1
unit
Src
2
units
3
units
Sink
3
1
The Max-Flow Problem
1
3
3
2
2
3
units
1
unit
Src
2
units
3
units
Sink
3
Blocking Flow
3
3
3
units
1
unit
Src
2
units
3
units
Sink
3
1
Residual Graph
1
3
3
2
2
3
units
1
unit
Src
2
units
3
units
Sink
2
1
Optimal Solution
1

LAZY ALLOCATION ALGORITHM
Dinic’s algorithm is required for a general network. We hasten to add that
the matching problem we are required to solve has some additional proper-
ties. To recognize that, we organize the trades on the stock being sold in as-
cending order (group A) and the trades on the stock being bought in
descending order (Group B). Thus, each trade has a rank associated with it.
Also, if there is a feasible edge between the ith vertex in group A and the jth
vertex in group B, then there is a feasible edge between the ith vertex and all
the vertices in group B with rank greater than j. Similarly, there is a feasible
edge between the jth vertex in group B and all the vertices in group A with
rank less than i. This is illustrated in the ordering of the nodes in Figure 10.2.
To perform lazy allocation, we start from the vertex with the lowest
rank in group A and saturate the edge connecting it to the lowest possible
rank in group B. When the entire trade quantity from the vertex is accounted
for, we move on to the next vertex and do the same and work our way to the
last vertex. The consequence of the lazy allocation is that on a graph with
this structure, there is no flow augmenting path on the associated residual
graph, and the allocation is optimal. An example of such an allocation
method is demonstrated in Figure 10.2, configuration B.
Although there may not be any flow augmenting paths, there may be an
alternate flow routing on the residual graph, such that the flow along the di-
rected edge is zero. This implies that there could potentially be redundant
optimal routings.
170
RISK ARBITRAGE PAIRS
