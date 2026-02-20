# Chapter 4: Kalman Filtering

**Part 1: Background Material**

*Pages 65-83*

---

52
INTRODUCTION
Control theory is a branch of engineering that deals with the control of en-
gineering systems. The engineering systems could be from diverse domains,
and the applications include controlling the power output of an automotive
engine, stabilizing the rate of rotation of an electric motor, and controlling
the “rate of reaction” (or the speed of a chemical process). The control of
these systems is exercised by the manipulation of so-called control variables.
For example, in the case of controlling the power output of an automotive
engine, the control variable could be the amount of fuel injected into the en-
gine. This would control the thrust of the piston and therefore the power
output from the engine. Similarly, in the other two examples, the control
variables could be the amount of current flowing through the motor coils or
the ambient temperature of a chemical process. Thus, the control variables
provide a harness that helps us to control the system effectively.
Prior to the proposal of Kalman filtering, the typical approach for sys-
tem control involved the specification of a fully comprehensive mathemat-
ical model describing the system dynamics. The model is usually formulated
in the form of a differential equation. This helps to determine in a quanti-
tative manner the effects of the control variables on system dynamics. Con-
trol is then effected by manipulating the variables as prescribed by the
model.
Along with the preceding approach also came a painful realization of its
limitations. The mathematical models may not be 100-percent accurate, as
there may be some approximations used in the modeling process. Addition-
ally, the instruments used to measure the system parameters may have some
built-in inaccuracies that could result in measurement error. To compound
things even further, there may also be some extraneous disturbances to the
system that cannot be anticipated and modeled in a deterministic fashion.
Hence, the aforementioned methodology becomes increasingly harder to
implement as the systems grow in complexity.
CHAPTER4
Kalman Filtering

Kalman Filtering
53
1Kalman, R. E. ( 1960). “A New Approach to Filtering and Prediction Problems.”
Transaction of the ASME Journal of Basic Engineering, 82(Series D), 35–45.
It was under these circumstances that the Kalman filter was proposed by
R. E. Kalman. He addressed these issues in a direct and practical manner and
presented his ideas in a ground-breaking article1 titled “A New Approach to
Linear Filtering and Prediction Problems.” The approach caught the atten-
tion and imagination of the engineering community, and the ideas found ap-
plication in multiple domains.
One of the key contributions of Kalman’s article is the notion of system
state,” or the current state of the system. It is represented as a vector of the
current values of various system parameters. The vector itself is deduced
from a set of measurements on the system that is in turn translated into
system-state terms. This translation is typically modeled as a linear equation.
Thus, the means to make observations and the equation translating the ob-
servation into the system state fully characterize the notion of system state.
Having established the notion of system state, Kalman proceeded to
cast a dynamical system in terms of system states. A dynamical system in
the Kalman-filtering approach is modeled as a sequence of transitions from
one system state to another. These transitions are also modeled as linear
equations.
Next, he asserted that to monitor the system effectively (for purposes of
control) it makes sense to make an assessment of the state that we are cur-
rently in and the state that we expect to transition to in the next time step.
In other words, we are in a situation where we are constantly predicting the
next system state and taking measurements to verify the predictions. The
Kalman filter provides a prescription to reconcile this sequence of predic-
tions followed by measurements to arrive at a sequence of optimal estimates
for system states. This approach to thinking of systems as a sequence of state
transitions was a radical departure from the thinking at the time. It started
a revolution of sorts in the field of control theory and marks the beginning
of a new era in the field commonly referred to by many as Modern Control
Theory.
So, how does this fit into our scheme of things? For one, we use the
Kalman-filtering technique to filter the noise from the observed spread in the
case of risk arbitrage. Describing this in the introduction therefore helps pro-
vide the context for its application later in the book.
To help to illustrate the Kalman-filtering ideas and also as a matter of
interest, we apply the Kalman-filtering concepts to smooth out a random
walk. Now, many practitioners of technical analysis make use of so-called
moving averages to smooth out or filter price series. This method of using
moving averages may be thought of as an attempt to estimate the sequence
of stock prices (states) after filtering out the noise. The common peeve

against the moving averages has always been that they tend to lag when
there is a sharp and sudden change in price movement. The Kalman filter
can help construct better smoothers. Although we do not delve deeply into
the matter, we believe that this approach may very well contain the seeds of
reasoning for the observation of the so-called Fibonacci retracements, which
is well documented in the area of technical analysis.
THE KALMAN FILTER
Continuing on the theme of the previous section, the Kalman-filtering
process can best be described as a three-step process of prediction, observa-
tion, and reconciliation or correction. In the prediction step, we predict the
next system state based on our knowledge of the current system state. Along
with it, we also estimate the error in our prediction. This completes the pre-
diction step.
54
BACKGROUND MATERIAL
The practical nature of the modeling process and solution approach
made the Kalman filter immediately applicable to a wide variety of sit-
uations. In fact, one of the first applications of the Kalman filter was
in the lunar module of Apollo 11, the spacecraft for the first landing on
the Moon. Therefore, if anything in the book should qualify as rocket
science, this definitely fits the bill. ☺

Kalman Filtering
55
Next we take a reading of the state of the system after allowing for a
fixed amount of time to elapse, the idea being that the system would now
have transitioned to the new state. The readings can be translated in system-
state terms based on a mathematical model. Similar to the prediction step,
we also estimate the error associated with our observation. The observation
along with an estimate of the error constitutes the observation step.
We now have two estimates for the states involved: one based on our
prediction and the other based on our observation. The natural next step is
then to reconcile the two state estimates, taking into account the magnitude
of the associated errors. Stating it differently, the predicted estimate is cor-
rected based on the observation. This is therefore called the correction step.
This reconciled estimate of the system state from the correction step is the
final estimate of the current system state.
The preceding process is then repeated again for the state at the next
time instance, making the Kalman filter a recursive prediction–correction
method. The preceding steps are also illustrated in the form of a diagram in
Figure 4.1.
The reader is probably now curious as to how the correction to the pre-
dicted value is effected. Let us discuss that briefly. Note that it is possible to
translate the prediction of the next state into a set of expected observations.
FIGURE 4.1
The Kalman Filtering Process.
Observation Step
Take Measurements
Prediction Step
Predict Next State
Estimate Prediction Error
Variance
Estimate Observation
Error Variance
Get Reconciled
State Estimate
+
Variance of
Estimate
Use Reconciled State Estimate for Prediction

Let us call this as the predicted observation. The equation for the corrected
state in a Kalman filter is given as
corrected State = predicted state + k (actual observation –
– predicted observation)
The difference between the actual observation and the predicted obser-
vation is called the observation innovation. Note that a fraction of the ob-
servation innovation is added as a correction to the predicted state. The
value of this fraction k is known as the Kalman gain. The Kalman-filtering
approach provides a prescription on what would be the most appropriate
value to use for k. This value is decided such that the corrected state has the
least amount of error variance associated with it.
Besides providing the prescription to reconcile the prediction and ob-
servation, Kalman also provided definitive proof that the process is indeed
optimal in the case where the mathematical models of state and observation
are both linear and the errors are drawn from independent Gaussian distri-
butions. We will, of course, not delve into the proofs, but rather try to ex-
plain the basic idea by way of illustrations. With that said, we introduce
some notation and formally list the steps involved in the Kalman-filtering
process.
Let Xt denote the state at time t. Note that the value for the state can
also be a vector; that is, the state has a multidimensional representation. The
mathematical model used to predict the state at time t in a Kalman filter set-
ting is typically of the form
Xt = AXt–1 + ut
(4.1)
where A is a matrix, Xt and Xt–1 are the state vectors at time t and t – 1, re-
spectively, and ut is the error vector that accounts for the impreciseness of
the model. Next we make an observation at time t. Let us call this observa-
tion Yt. The measurements made are a linear combination of the state ele-
ments and therefore can be written as
Yt = HXt + vt
(4.2)
In this scenario the values of the matrices A and H are known. Initially
we make a prediction of the state at time t, knowing all the state informa-
tion up to time t – 1. Let us denote this estimate
. The error is measured
as the variance in the case of a single dimensional state and as a covariance
matrix in the case of a multidimensional state.
Let us denote it generally as
. Just as in the case of the predicted
value, the measurement also has an error variance/covariance matrix associated
ˆ
|
Pt t −1
ˆ
|
Xt t −1
56
BACKGROUND MATERIAL

Kalman Filtering
57
with it. Let us call that R. We are now ready to formally list the steps in the
Kalman-filtering process as follows:
1. Evaluate
and
using the state equation.
2. Find the observation Yt and R by observing the system.
3. Evaluate Kt, also known as the Kalman gain, which will be used to ob-
tain the linear minimum error variance estimate.
4. Evaluate
given by
.
5. Finally, evaluate Pt, the error variance/covariance of
.
These steps are repeated again for the next time step. The formulas for
the evaluations at each step are relegated to the appendix at the end of this
chapter. Upon examining the equations in the appendix, one can say that
they do seem a little cryptic, and the reasoning and rationale behind them is
not evident. In the subsequent sections we will illustrate the ideas behind the
equations.
THE SCALAR KALMAN FILTER
In this section, we will discuss the estimation of the value of a constant. Let
us first examine how to do it in normal course. The typical method would
be to take multiple measurements of the value and use the average of the
measured values as an estimate of the constant. The reasoning behind the
approach is that the measurements could have errors associated with them;
that is, some measured values could be greater than the true value of the
constant, and others could be lower. By taking an average of the values, we
expect the errors to cancel each other out. More precisely, the standard de-
viation of the error in the average goes down by a square root of n factor,
where n is the number of measurements.
The consequence of this method is in fact a well-known statistical con-
cept. By increasing the number of observations of a constant variable and
taking averages, we can make the error in our estimate of the constant as
small as desired.
However, a caveat to that approach is that we will need to wait until the
last of the n measurements have been completed before coming up with an
estimate of the constant (which may not be a bad idea at all). The Kalman
filter, however, makes an estimate of the value of the constant based on the
current available information and updates the estimate as and when more
observations are made. Of course, the result after n observations in both
cases will be the same.
ˆ
|
Xt t
ˆ
ˆ
|
|
X
K Y
HX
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
ˆ
|
Pt t −1
ˆ
|
Xt t −1

Note that if the error variances associated with different observations
are the same, then a simple average will be fine. However, in the case where
the observed values have different levels of accuracy, we would like to assign
more weight to the observations with greater accuracy. In such cases, instead
of taking a simple average that weights each point uniformly, a weighted av-
erage solution would be more appropriate. We will illustrate how to address
the weighted average situation using the Kalman filter concepts and thereby
hope to provide some insight to the calculation of the Kalman gain.
In the estimation of the constant value, the system state is the one-
dimensional constant value itself. Let us say that our current estimate of the
constant value is
with error in the estimate being ei, that is,
(4.3)
x is the true value of the constant. Although we do not know what the exact
value of ei is, we do know that it has a zero mean and known variance given
by
. Let us now do the prediction step. Since the value stays a constant,
our prediction for the next state is the current value itself. Therefore, we have
(4.4)
Next we make a measurement. Let us call the measurement of the constant
value yi and the error associated with it hi with zero mean and known vari-
ance given as
. Therefore at the end of the measurement step, we have the
observation
(4.5)
We now have a prediction and an observation, and we wish to reconcile the
two values. We do this in the reconciliation/correction step where we correct
the predicted value based on the observation. Writing out the correction
equation, we have
(4.6)
Note that this can be rewritten as
(4.7)
That is, the corrected state estimate is a weighted average of the two state
estimates, with k, the Kalman gain, being the weight. The choice for the
ˆ
ˆ
|
|
x
k x
ky
i
i
i
i
i
+
+
+
=
−
(
)
+
1
1
1
1
ˆ
ˆ
ˆ
|
|
|
x
x
k y
x
i
i
i
i
i
i
i
+
+
+
+
=
+
−
(
)
1
1
1
1
y
x
y
i
i
i
i
=
+
( ) =
η
ση
, var
,
2
ση,i
2
ˆ
ˆ ,
ˆ
|
|
,
x
x
x
i
i
i
i
i
i
+
+
=
(
) =
1
1
2
var
σ ε
σ ε,i
2
ˆ |
x
x
i i
i
=
+ ε
ˆxi
58
BACKGROUND MATERIAL

Kalman Filtering
59
Kalman gain must be such that the error variance of the final estimated
state is minimized. Writing out the variance for the final state estimate we
have
(4.8)
The task is now to find the value of k that minimizes the variance. In-
stead of doing the derivation mathematically, we will arrive at the value of
k by analogy to some high school circuit theory. Consider the parallel circuit
as shown in Figure 4.2.
The fraction of current flowing into each arm of the circuit k and 1 – k
is shown in Equation 4.10. According to Ohm’s law, the current flow
chooses the path of least resistance, and the flow on each arm is inversely
proportional to the resistance of that arm. According to Kirchoff’s law, the
sum of the current flowing through each arm of the circuit must be equal to
the total current flow I. Also, the flow of current is such that minimum en-
ergy is expended in the process. The energy of the circuit is given as
(4.9)
Equating
, it is now easy to see the similarity between
the two situations. The fraction of current and the Kalman gain is given as
(4.10)
k =
+
σ
σ
σ
ε
η
ε
2
2
2
R
R
ε
ε
η
η
σ
σ
=
=
2
2
 and
E
I
k R
k R
=
−
(
)
+




2
2
2
1
ε
η
var ˆ
var ˆ
var
|
|
,
,
x
k
x
k
y
k
k
i
i
i
i
i
i
i
+
+
+
(
) =
−
(
)
(
) +
( ) =
−
(
)
+
1
1
2
1
2
2
2
2
2
1
1
σ
σ
ε
η
FIGURE 4.2
A Parallel Circuit.
Re
Rh
I(1-k)
I.k
I

The effective resistance of the circuit or the equivalent variance of the com-
bination is given as
(4.11)
Having determined the value of k, we can now compute the corrected
state and the variance of the corrected state. The process is now repeated
again for the next measurement until we reach the last of the planned n
measurements. The final outcome of taking a weighted average after mak-
ing all the measurements will work out to be the same value calculated using
the Kalman procedure.
FILTERING THE RANDOM WALK
Let us now discuss the application of the Kalman filter to the random walk.
From Chapter 2, on time series, we know that a random walk series is a sim-
ple sum of white noise realizations up to the current time. In other words,
the next point in the random walk series is evaluated by adding to the cur-
rent point a random drawing from a Gaussian distribution. Also note that
this has relevance to stock prices, as the logarithm of stock prices is typically
modeled as a random walk.
Now suppose we are assigned the task of watching the random walk.
The outcome of the watching exercise is to come up with the random walk
series. In stock price terms, the watching exercise translates to coming up
with a time series of stock prices. To do that, we observe the prices at regu-
lar time intervals and record them. The resulting sequence of values consti-
tutes a random walk, and our mission is accomplished. Note that the last
traded price at each instance is known without error, and it is therefore pos-
sible to observe the series without error. And if there is no error in the ob-
servation, then the Kalman filter model does not apply. So why do we even
attempt such an exercise?
We address this matter in the following discussion. Broadly speaking,
the price at any given time instance may be construed as the price at which
the supply meets demand. Let us call this the equilibrium price. Let us now
frame the aim of the watching exercise as generating the sequence of equi-
librium prices over consecutive time intervals. In this context, the periodic
measurement approach amounts to using the observed price at a specific
time as the equilibrium price for the time interval. It is now easy to make
the case that the prices at the end of regular chunks of time are indeed ap-
R
x
R R
R
R
i
i
=
(
) =
+
=
+
+
+
var ˆ
|1
1
2
2
2
2
ε
η
ε
η
ε
η
ε
η
σ σ
σ
σ
60
BACKGROUND MATERIAL

Kalman Filtering
61
proximations of the equilibrium price for the time chunk, and the notion of
observation error begins to make sense. It is therefore definitely reasonable
to apply Kalman-filtering ideas to stock price series with the logarithm of
prices modeled as a random walk.
Summarizing the discussions so far, we have assigned ourselves the task
of watching a random walk and making observations at regular time inter-
vals. Each of the observations has a measure of error associated with it. The
purpose of the exercise is to come up with a plausible set of system states.
Keeping with the notational conventions already established, let us de-
note the sequence of observations starting from time t = 0, the beginning of
our watching exercise as yt, and the true states as xt. The observation equa-
tion may be written yt = xt + et; that is, the observation is the true state plus
some error. Now, according to the definition of the random walk, we also
have xt = xt–1 + et (the current state is the previous state plus an innovation).
Writing this as a sequence of predictions and observations, we have
y0 = x0 + e0
(observation)
x1 = x0 + e1
(prediction)
y1 = x1 + e1
(observation)
x2 = x1 + e2
(prediction)
y2 = x2 + e2
(observation)
. . .
Writing the equations in matrix form, we have
For notational convenience let us denote the system of equations as
Y2 = H2X2 + h2
The 2 in the subscript is the index of the state and is indicative of the num-
ber of state estimates used in forming the equations. The above is a set of five
equations with three unknown values x0,x1,x2. Given that there are more
equations than unknowns, the system is also referred to as an overdeter-
mined set. If the errors at each stage are drawn from identical, independent
y
y
y
x
x
x
e
e
e
0
1
2
0
1
2
0
1
1
2
2
0
0
1
0
0
1
1
0
0
1
0
0
1
1
0
0
1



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

=
−
−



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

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
+
−
−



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

ε
ε

normal distributions, then the typical solution to the overdetermined set is
obtained by applying the least squares method:
(4.12)
That is, we multiply both sides by the transpose of H2, to get a system of
three equations with three unknowns and then solve the system of equa-
tions. This would be our solution method in the normal course.
Now let us move on to the next observation y3. Upon obtaining the new
data point, the estimate of our state is determined by the solution of the
equation
Y3 = H3X3 + h3
a system of seven equations with four unknown variables. We could then use
the typical approach to solve the overdetermined equations and obtain an
estimate for the value of x3. Note, however, that as the number of observa-
tions increases, the size of the matrices grows, and the computational costs
could potentially go up. It is here that the Kalman-filtering algorithm comes
to our rescue. The results from the previous computations are used in an it-
erative fashion to estimate the value of the next state. The value of x2 and its
variance as calculated in the previous step is used in the evaluation of the
state x3, thereby keeping the computational cost of evaluating the next step
the same regardless of how far down the time scale we are.
Regardless, the end result of the state estimate in the Kalman-filtering
case is the same as solving the set of equations using the least squares ap-
proach. Note that we have made an important assumption in the process;
that is, the state variance at each time step is equal to the observation vari-
ance. (This is in addition to the assumption of independence of the error dis-
tributions.) Thus, with the preceding assumptions, the Kalman filter boils
down to a least squares solution of equations. The twist is that the solution
is calculated in a recursive fashion. This version of the Kalman filter is there-
fore known as the recursive least squares method.
The assumption of identical and independent error distributions mani-
fests itself in the covariance matrix of the errors. The independence also im-
plies that the errors are not correlated. Therefore, the off-diagonal elements
in the covariance matrix are all zero. The diagonal elements in the covari-
ance matrix are the variances of the error terms. If they are drawn from iden-
tical distributions, then the variances should be the same. Therefore, the
covariance matrix in this case may be represented as the identity matrix mul-
tiplied by a constant.
Let us now turn our attention back to the solution of the preceding
model. It turns out that the estimated state at a given time for that set of
X
H H
H Y
T
T
2
2
2
1
2
2
= (
)
−
62
BACKGROUND MATERIAL

Kalman Filtering
63
equations can be represented as a weighted linear combination of the obser-
vations. Additionally, the weights are actually ratios of Fibonacci numbers.
The Fibonacci sequence of numbers is constructed starting from two seed
numbers, F0 = 0 and F1 = 1. The next number in the series is generated by
adding the last two numbers in the series, Fn = Fn–1 + Fn–2. Applying the for-
mula in an iterative fashion, we obtain the Fibonacci sequence as follows:
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, . . . .
There are a variety of situations in which the Fibonacci numbers appear.
Some sources of information on Fibonacci numbers are listed in the refer-
ence section. In any case, the solution to our problem, that is, the estimate
of state x2, is given as
Similarly, x3 is given as
In general, if we are to estimate xT, then
xT = w0yT + w1yT–1 + w2yT–2 + . . . .
(4.13)
where
(4.14)
Note that the first weight is the ratio of two consecutive Fibonacci numbers.
The ratio
approaches the value g. The value g is famously known as
the golden mean ratio. It is given by the formula
and has
an approximate value of 1.618. The first weight in the observation is actu-
ally the reciprocal of the ratio 1⁄g ≈0.618. The subsequent weights are 1⁄g
3,
1⁄g
5, . . . . and so on. To see that the second ratio is 1⁄g
3, consider the following:
(4.15)
F
F
F
F
F
F
F
F
g
T
T
T
T
T
T
T
T
2
1
3
2
1
2
1
3
2
1
2
2
1
2
2
1
1
2
1
1
2
1
3
1
+
(
)−
+
(
)
+
(
)−
+
(
)−
+
(
)−
+
(
)−
+
(
)−
+
(
)
=
≈
g =
+




1
5
2
/
F
F
T
T
2
1
2
1
1
(
)
(
)
+
+
−
w
w
w
w
F
F
F
F
F
F
F
F
T
T
T
T
T
T
T
T
0
1
2
2
1
1
2
1
2
1
3
2
1
2
1
5
2
1
1
2
1
,
,
,
,
,
,
,
,
…
) =
…






+
(
)−
+
(
)
+
(
)−
+
(
)
+
(
)−
+
(
)
+
(
)
x
y
y
y
y
3
3
2
1
0
13
21
5
21
2
21
1
21
=
+
+
+
x
y
y
y
2
2
1
0
5
8
2
8
1
8
=
+
+

We will once again draw attention to the fact that the solution presented
in Equation 4.15 stays valid only when the state variance is equal to the ob-
servation variance. In other situations, we need to obtain an estimate of the
state and observation variance at each time step. We will therefore conclude
this section with a brief discussion on the estimation of the state and obser-
vation variances.
In general random walk terms, the state variance can be estimated as the
variance of the innovations. Modeling the stock price series as a random
walk, the innovations correspond to the period returns of the price series.
The state variance in this case is therefore the variance of the period returns.
This calculation is rather commonplace in financial circles and is often re-
ferred to as historic volatility. The observation variance is, however, a tricky
issue. Let us assume that in addition to the closing price in a time interval,
we also observe the high and low stock prices within the interval. The vari-
ance of the error in the observation must be the volatility of the stock price
in the time period. This volatility is characterized by high and low values.
Several methods to estimate the volatility based on the high–low prices exist,
and the references are provided in the reference section. One may use any
one of the methods described in the papers in the appendix to estimate the
observation variance. Once the state and observation variances are known,
we are ready to apply the Kalman-filtering approach.
APPLICATION: EXAMPLE WITH THE
STANDARD & POOR INDEX
Is it conceivable that the observation and innovation variance will be the
same? Why not? After all, they are both representative of the volatility of the
same underlying random walk. Let us therefore see how we fare in practice.
We apply the random walk-filtering process with all its assumptions on the
Standard & Poor (S&P) index. We use the closing prices of the S&P index
depository receipt (spidr) with ticker SPY in our example. As discussed in
the section Filtering the Random Walk, we use Equation 4.13 to determine
the state of the process at a given time. The weights in Equation 4.15 are
determined using Fibonacci numbers. Note that if we decide to use T + 1
observations in the state estimation process, the weight of the last data
point according to Equation 4.14 is given by
. This is the fraction
of the oldest data point used in the estimate. It turns out that this value ap-
proaches zero rather quickly, and its contribution to the value of the state
becomes insignificant as T increases. In order to demonstrate the point, we
constructed a plot of the reciprocals of the Fibonacci series in Figure 4.3.
1
2
1
F T
(
)
+
64
BACKGROUND MATERIAL

Kalman Filtering
65
Therefore, numerically speaking, it may be sufficient to use, say, the last
10 observations in the state estimation process. Table 4.1 lists the weightings
to use for the 10 observations.
With the available weights and the observations, the computation
process becomes a simple calculation of the weighted average of the ob-
served values, resulting in a unique sequence of states. This set of states is
optimal under the assumptions discussed.
Although this is all nice, note that the typical user of moving averages
probably works with them over multiple time periods. The time periods are
used to modify the coarseness of the approximation, and it may be argued
that looking at moving averages calculated over multiple time frames gives
FIGURE 4.3
Reciprocals of Fibonacci Numbers.
0
2
4
6
8
10
12
14
16
18
20
Index
0.0
0.2
0.4
0.6
0.8
1.0
Reciprocals of Fibonacci Numbers
TABLE 4.1
Reciprocals of Fibonacci Numbers.
1
2
3
4
5
6
7
8
9
10
0.6180
0.2360
0.0901
0.0344
0.0131
0.0050
0.0019
0.0007
0.0002
0.0001

the technical analyst additional information. The question before us now is,
therefore, how can we fine-tune the coarseness of the approximations using
the Kalman filter?
To achieve varying levels of coarseness using the Kalman filter, we make
use of an important property that relates to the sampling of a random walk
sequence; that is, the random walk sequence sampled at any frequency results
in a random walk sequence. To see why that is, consider a random walk se-
quence with observations at times 1, 2, 3, and so on. By definition, the ob-
servation at time 1 plus a value drawn from a normal distribution gives the
observation at time 2, and so on. Now let us sample the random walk at half
of the original observation frequency. This results in a new sequence with
the values for the times 1, 3, 5, and so on. Note that the value at time 3 is
given by the value at time 1 plus a drawing from a normal distribution to get
it to time 2, and then again by adding another drawing from a normal dis-
tribution to get it to time 3. Thus, the transition from time 1 to time 3 is ef-
fected by summing two random drawings from independent normal
distributions and, in turn, adding it to the value at time 1. But the sum of
66
BACKGROUND MATERIAL
FIGURE 4.4
Kalman Smoothing of Random Walk.
0
4.40
4.45
4.50
4.55
4.60
10
20
30
40
50
60
70
Days
Log of S&P daily close
Smoothing with two-period sampling

Kalman Filtering
67
two independent normal random variables may itself be treated as a draw-
ing from a normal distribution with an adjustment to the variance of the dis-
tribution. Therefore, the transition from time 1 to time 3 is also effected by
adding the value at time = 1 to a drawing from a normal distribution. This
therefore fits the definition of a random walk sequence. We only need to
apply this idea in an iterative fashion to see that the random walk sequence
sampled at any frequency results in a random walk.
Armed with this information, we can conclude that the Kalman smooth-
ing approach may be applied to the random walk sequence sampled at mul-
tiple frequencies to achieve varying degrees of coarseness. In our example,
we calculate the state values by sampling the random walk at half the fre-
quency of the available data. Suppose we need to calculate the value of the
state at time t = 22. We use the observations y22,y20,y18, . . . . Similarly, to es-
timate the state value at time t = 23, we use the observation values
y23,y21,y19, . . . . The resulting smoothing on the logarithm of the S&P prices
is shown in Figure 4.4.
SUMMARY
The Kalman filter is an optimal state estimation process applied to a dy-
namic system that involves random perturbations.
Inherent in any discussion on the Kalman filter are the notions of state
and observation.
Kalman filtering may be summarized as a three-step process comprising
prediction, observation, and correction, or reconciliation of the predic-
tion with the observation.
The simplest case of the Kalman filter reduces to finding the average of
n numbers.
The recursive least squares method is also a special case of the Kalman
filter that may be applied to filtering random walks.
When the state and observation variances are the same, that is, the sig-
nal-to-noise ratio is unity, then the estimation of the Kalman states for
a random walk boils down to a weighted average of the observations,
with the weights formed by ratios of Fibonacci numbers.
The degree of smoothness to be achieved in a random walk can be con-
trolled by varying the sampling rate of the random walk sequence.
FURTHER READING MATERIAL
Kalman Filter
Maybeck, Peter S. Stochastic Model, Estimation and Control. (San Diego, California:
Academic Press, 1979).

Harvey, A. C. Forecasting, Structural Time Series Model and the Kalman Filter.
(Cambridge, UK. Cambridge University Press, 1991).
Variance Calculation
Ismail, Malik Magdon and Amir Atiya. “A Maximum Likelihood Approach to Vari-
ance Estimation for a Brownian Motion Using the High Low and Close.” Quan-
titative Finance (forthcoming).
Rogers, L. and S. Satchell. “Estimating Variance from High Low and Closing
Prices.” Annals of Applied Probability 1, no. 4 (1991): 504–512.
Rogers, L., S. Satchell and Y. Yoon. “Estimating the Volatility of Stock Prices: A
Comparison of Methods That Use High and Low Prices.” Applied Financial
Economics 4 (1994): 241–247.
Fibonacci Series
Huntley, H. E. The Divine Proportion: A Study in Mathematical Beauty. (New York:
Dover Publications, 1970).
Fischer, Robert. Fibonacci Applications and Strategies for Traders. (New York: John
Wiley & Sons, Inc., 1993).
68
BACKGROUND MATERIAL

APPENDIX
We describe the formulas for the Kalman filtering steps here. The notation
we use is the same as that discussed in the section on the Kalman filter.
1. Evaluate
and
using the state equation.
2. Find the observation Yt and R by observing the system. Note that we
have the matrix H defined as follows:
Yt = HXt + vt
3. Compute the Kalman gain Kt.
4. Evaluate
given by
.
5. Evaluate
.
ˆ
ˆ
|
|
P
KH P
KH
KRK
t t
t t
T
T
=
−
(
)
−
(
)
+
−
1
1
1
ˆ
|
Pt t
ˆ
ˆ
|
|
X
K Y
HX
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
K
P H
HP H
R
t
t
T
t
T
=
+
(
)
−
ˆ
ˆ
1
ˆ
ˆ
ˆ
ˆ
|
|
|
|
X
AX
P
AP
A
t t
t
t
t t
t
t
T
−
−
−
−
−
−
=
=
1
1
1
1
1
1
ˆ
|
Pt t −1
ˆ
|
Xt t −1
Kalman Filtering
69
