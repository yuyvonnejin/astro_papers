# Estimating Distances from Parallaxes

**Authors**: Coryn A.L. Bailer-Jones
**Year**: 2015
**Journal/Source**: ArXiv (Tutorial Article)
**Pages**: 18
**PDF**: papers/distance_from_parallaxes.pdf

---

## What This Paper Does

This tutorial explains how to correctly estimate stellar distances from parallax measurements using Bayesian inference. The paper identifies critical problems with naive distance estimation (r = 1/ϖ) and systematically explores proper priors and posterior-based estimators. It compares several prior models and demonstrates how prior choice dramatically affects distance estimates, especially for large parallax errors and non-positive parallaxes.

---

## Key Methods and Techniques

### Likelihood Function
- Measured parallax ϖ is normally distributed around true parallax ϖ_true with error σ_ϖ
- Likelihood: P(ϖ | r, σ_ϖ) where r is the true distance

### Prior Selection (Core Focus)
1. **Improper Uniform Prior** - Fails catastrophically
2. **Truncated Uniform Prior** - Better but limited
3. **Constant Volume Density Prior** - Models realistic star distribution
4. **Exponentially Decreasing Prior** - Smooth, asymptotic behavior

### Posterior Computation
- Unnormalized posterior: P*(r | ϖ, σ_ϖ) = P(ϖ | r, σ_ϖ) × P(r)
- Normalized posterior: P(r | ϖ, σ_ϖ) when possible
- Mode/median used for distance estimation

### Estimators Tested
- **Mode** - Most robust across all prior models
- **Mean** - Strongly influenced by prior for large parallax errors
- **Median** - Similar to mean, less useful
- **Simple inversion** (1/ϖ) - Fails fundamentally

### Validation Strategy
- Empirical tests with simulated data (known true distances)
- Metric: bias b(f_true) = E[r_est - r_true]/r_true
- Metric: standard deviation s(f_true) of scaled residuals
- Tests show estimator quality as function of fractional parallax error f_true = σ_ϖ/ϖ_true

---

## Main Results

### Improper Uniform Prior (P(r) ∝ 1)
- Posterior infinite, non-normalizable
- Mode: r_est = 1/ϖ (simple inversion)
- Extreme bias for large f_true (>0.2)
- Cannot produce meaningful uncertainty estimates
- Rejects non-positive parallaxes

### Truncated Uniform Prior (P(r) = 1/r_lim for 0 < r ≤ r_lim)
- Posterior normalizable with truncation
- Reduces bias compared to improper
- Still problematic: rejects >10% of data when f_true > 0.25
- Bias ~0.025 at f_true = 0.25, linearly increases

### Constant Volume Density Prior (P(r) ∝ r²)
- Models uniform star distribution in 3D space
- Posterior has multiple modes for some f values
- Handles non-positive parallaxes naturally (shifts probability rightward)
- Extreme modes at r = r_lim for f > 1/√8 ≈ 0.354
- Performance depends critically on choice of r_lim
- Best results: reject extreme/undefined modes rather than truncate

### Exponentially Decreasing Prior (P(r) ∝ r²e^(-r/L))
- Smooth asymptotic behavior to zero
- No sharp discontinuities
- Single/multiple modes depending on f and L
- Cubic equation for mode finding: r³/L - 2r² + σ_ϖ/σ_ϖ² - 1/σ_ϖ² = 0
- **Best overall performance**: no bias even for f > 0.3 (unlike other priors)
- Standard deviation similar to r² prior but cleaner behavior
- Handles non-positive parallaxes smoothly
- Mode at lower distances for increasingly uncertain measurements

### Gaia/Hipparcos Application
- Only ~20% of Gaia catalogue has f_true < 0.2
- ≥800 million stars require careful prior choice
- Should use astrophysical parameters (extinction, absolute magnitude) to improve estimates
- Recommend 5% and 95% quantiles for confidence intervals

---

## Key Equations and Formulas

**Likelihood Function:**
```
P(ϖ | r, σ_ϖ) = (1/σ_ϖ√(2π)) exp[-(ϖ - 1/r)² / (2σ_ϖ²)]
```

**Improper Posterior:**
```
P*(r | ϖ, σ_ϖ) = P(ϖ | r, σ_ϖ) [if r > 0, else 0]
```

**Constant Volume Density Prior:**
```
P(r) = 1/r_lim  [0 < r ≤ r_lim]
P(r) = 0        [otherwise]
```
Posterior mode:
```
r_est = 1/ϖ           [if 0 < 1/ϖ ≤ r_lim]
r_est = r_lim         [if 1/ϖ > r_lim (extreme mode)]
r_est = r_lim         [if ϖ ≤ 0]
```

**Exponentially Decreasing Prior:**
```
P(r) = (1/2L³)r²e^(-r/L)  [if r > 0]
P(r) = 0                   [otherwise]

P*(r | ϖ, σ_ϖ) = (r²/σ_ϖ) exp[-1/(2σ_ϖ²)(ϖ - 1/r)²] e^(-r/L)
```

**Mode Finding (Constant Volume Density):**
```
r_min, r_mode = (1/(ϖ·4f²)) (1 ± √(1 - 8f²))
```

**Mode Finding (Exponential Decay):**
```
r³/L - 2r² + σ_ϖ/σ_ϖ² - 1/σ_ϖ² = 0
```

---

## Limitations and Caveats

1. **Prior Dependence**: Distance estimates heavily depend on prior choice, especially for f_true > 0.2
2. **Sharp Cutoffs Cause Bias**: Truncated uniform prior creates artificial discontinuities
3. **Mismatch Problems**: Poor results if data distribution doesn't match prior assumptions
4. **Non-Positive Parallaxes**: Simple inversion undefined; all robust methods must handle these specially
5. **Information Poverty**: For f > ~0.3, data becomes too noisy; prior dominates inference
6. **r_lim Sensitivity**: Constant volume density results sensitive to maximum distance assumption
7. **No Perfect Estimator**: Mode is most robust but mean/median can be more interpretable
8. **Extreme Modes**: Exponential prior can have bimodal posteriors requiring careful selection

---

## Connections to Other Work

- **Bayesian Framework**: Builds on standard Bayesian inference literature
- **Stellar Physics**: Incorporates realistic galaxy volume density (P(V) ∝ 1/r²)
- **Gaia Mission Context**: Directly applicable to Gaia DR1/DR2 astrometry
- **Hipparcos Legacy**: Compares performance to historical Hipparcos catalogue methods
- **Bias Corrections**: Critiques literature attempts (Lutz & Kelker, Smith 2003) as insufficient

---

## Open Questions / Future Work

1. **Multi-Parameter Priors**: Could incorporate colors, magnitudes, extinction into joint prior
2. **Galaxy-Specific Models**: Different priors for Galactic vs. extragalactic objects
3. **Dynamic r_lim**: Survey-specific maximum distances based on detection limits
4. **Hierarchical Modeling**: Population-level priors informed by large catalogues
5. **Bimodal Posteriors**: Better strategies for choosing modes when multiple exist
6. **Prior Validation**: Empirical tests with real survey data to validate theoretical priors

---

## Relevance to RV/Transit Research

**Direct Applicability:**
- RV and transit studies depend critically on accurate distances for luminosity, radius, age estimates
- Stellar masses from RV require distance-dependent absolute magnitude calculations
- Transit planet radii scale directly with stellar radius, which depends on distance estimates

**Exoplanet Context:**
- Gaia distances revolutionized exoplanet characterization but require proper uncertainty treatment
- Parallax errors >20% common for faint host stars
- Biased distance estimates propagate to planetary parameters (especially true radius)
- Confidence intervals recommended (5%-95% quantiles) not simple ±σ

**Practical Implications:**
- Cannot use 1/ϖ for distant or uncertain parallaxes
- Mode estimator preferred for consistency across samples
- Prior choice should reflect survey depth and stellar population
- Gaia early releases (DR1/DR2) needed careful treatment of high-f_true stars

---

## Detailed Section Notes

### Section 1-2: Introduction & Problem Setup
- Parallax is foundational to cosmic distance ladder
- Simple inversion r = 1/ϖ fails when measurement uncertainty large
- Bayesian approach necessary to combine data (likelihood) with domain knowledge (prior)
- Posterior multimodal for some parameter ranges

### Section 3: Improper Uniform Prior
- Assumes no prior information ("uninformative")
- Results in infinite posterior that cannot be normalized
- Mode = 1/ϖ independent of uncertainty
- Posterior extends to infinity, no mean/median/percentiles definable
- Cannot distinguish small ϖ uncertainty from large ϖ uncertainty

### Section 4: Truncated Uniform Prior with Empirical Testing
- Simple truncation at r_lim improves but insufficient
- Empirical test procedure: (1) assign f_true, (2) draw r_true from P(V)∝r² distribution, (3) simulate noisy parallax, (4) compute r_est, (5) calculate bias and scatter
- Results show ~20% of samples rejected for f_true > 0.2 with 10% truncation limit
- Bias and standard deviation explode for f_true > 0.22

### Section 5: Constant Volume Density Prior
- P(r)∝r² represents uniform distribution in 3D space
- Natural astrophysical assumption for nearby galaxy
- Normalized by truncating at r_lim
- Multiple modes appear: minimum at r_min and mode at r_mode for f < 1/√8
- Extreme mode at r_lim for f > 1/√8 signals data-prior tension
- Rejection of extreme/undefined modes better than truncation approach

### Section 6: Exponentially Decreasing Prior
- P(r)∝r²exp(-r/L) models realistic Galaxy where most stars nearby
- Length scale L typically 10³-10⁴ pc
- Smooth behavior: no discontinuities, handles all f values
- Cubic equation governs mode; different roots for different parameter ranges
- Best estimator for realistic scenarios with large f

### Section 7: Posterior Analysis and Mode Estimation
- Mode calculation via differentiation of posterior
- Mean/median computationally expensive (numerical integration required)
- Mode most practical and least biased across all tested priors
- When data/prior mismatch: exponential prior still performs well

### Section 8: Bias Correction Discussion
- Literature attempts insufficient (Lutz & Kelker 1973, Smith 2003, Francis 2013)
- Bias corrections only valid under specific restricted conditions
- Better approach: improve prior than apply ad hoc corrections
- Sensitivity analysis essential: test on different true distance distributions

### Section 9: Prior & Estimator Selection
- No universal best prior; choose based on available information
- Simplicity principle: use minimal assumptions consistent with constraints
- Exponentially decreasing prior recommended for general Gaia-like surveys
- Report quantiles (5%-95%) not standard deviation; r strictly positive
- Two-component prior option for mixed populations (Galactic + extragalactic)

### Section 10: Hipparcos & Gaia Application
- Gaia early releases: only 20% stars have f_true < 0.2
- ~800 million stars need careful distance estimation
- Current astrometric accuracy insufficient without spectrophotometric constraints
- Recommend using extinction, absolute magnitude from spectroscopy
- Confidence intervals critical for downstream science
- Hipparcos catalogue contains many biased distances by historical standards

---

## Summary

This tutorial provides actionable guidance for distance estimation from parallaxes in the Gaia era. The central insight is that **prior choice is not optional but critical for robust results**, especially when parallax errors are large (f > 20%). The exponentially decreasing volume density prior emerges as most generally applicable, avoiding sharp discontinuities and extreme modes. For exoplanet and RV applications, proper distance treatment directly impacts derived planetary parameters, making this methodology essential for modern stellar and planetary research.
