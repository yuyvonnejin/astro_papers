# A Box-Fitting Algorithm for Detecting Periodic Transits

**Authors**: G. Kovács, S. Zucker, T. Mazeh

**Year**: 2002

**Journal/Source**: Astronomy & Astrophysics (ApJ)

**Pages**: 9

**PDF**: papers/BoxFitting.pdf

---

## What This Paper Does

Presents the Box Least Squares (BLS) algorithm for detecting periodic transit signals in stellar photometry data. The method fits a predetermined box-shaped transit model to binned light curve data and uses a Signal Detection Efficiency (SDE) metric to identify statistically significant periodic dips. The algorithm is optimized for detecting exoplanet transits and outperforms competing methods (W-R, L-K, DFT, FLS) in computational efficiency and detection power across a range of signal-to-noise ratios.

---

## Key Methods and Techniques

- **Box-fitting approach**: Assumes a simple two-level transit model (out-of-transit constant brightness and in-transit reduced brightness), avoiding assumptions about transit shape details

- **Binned folded time series**: Divides phase space into m bins and computes average flux in each bin to reduce noise and improve signal detection

- **Signal Detection Efficiency (SDE)**: Primary detection statistic that compares observed flux variation at trial period to noise statistics. Scales as sqrt(n*q) where n is number of bins and q is fractional transit length

- **Frequency grid search**: Systematically tests trial frequencies across search space to find periodicity, with typical search of 5000 trial frequencies

- **Probability Distribution Functions (PDFs)**: Derives theoretical and empirical PDFs of SDE under pure noise conditions to establish detection thresholds

- **Dip Detection Efficiency (DDE)**: Measures ability to distinguish signal from noise based on effective SNR, derived from statistical assumption of Gaussian noise

- **Comparison methodology**: Benchmarks against W-R (Welch-Reber), L-K (Lomb-Komberg), DFT (Discrete Fourier), and FLS (Fourier Least Squares) methods using standardized test cases

---

## Main Results

- **SDE scaling**: SDE depends on transit phase and bin size; strong variation occurs when transit spans multiple bins; maximum stability achieved with ~20-50 bins

- **Pure noise behavior**: PDFs of SDE under noise-only conditions follow empirically-determined power law with fitted parameters (a=0.67, b=0.36, c=0.83), enabling reliable thresholds

- **Signal detection power**: SDE increases linearly with alpha (effective SNR) above alpha=6, establishing minimum SNR threshold of ~6 for reliable detection

- **Method comparison**: BLS outperforms competing methods in signal-dominated regime with lower SDE values in pure noise; W-R method produces wider transition regions and higher baseline SDE; L-K method fails at low SNR but improves at high SNR; DFT unreliable for short transit durations

- **Computational efficiency**: BLS execution time scales linearly with number of test frequencies and data points; substantially faster than DFT and FLS methods (Table 1: BLS ~4 sec vs DFT ~7-25 sec for typical configurations)

- **Robustness**: Algorithm remains stable across varying transit phases and bin sizes; particularly effective when transit length is small compared to period

---

## Key Equations and Formulas

- **Signal Detection Efficiency (SDE)**: Compares observed statistics at trial frequency to background noise levels; basic form is SDE = (SR_peak - SR_avg) / sd(SR), where SR is spectral response, peak is highest SR value tested, avg is mean SR

- **Probability Distribution**: Under pure noise assumption, probability of SDE exceeding threshold X follows: P(SDE > X) = 2(1 - Φ(aX + b)), where Φ is cumulative Gaussian distribution function with fitted parameters a and b

- **Dip Detection Efficiency**: DDE = 1.6 * sqrt(nq) / 2π, relates effective SNR to detection capability; shows linear scaling with transit depth-weighted bin count

- **Effective SNR parametrization**: α = σ/sqrt(nq), where σ is effective noise standard deviation, used to characterize signal strength relative to noise

- **SDE scaling with noise**: E[SR²(i₁,i₂)] = S₀ + σ²/n; σ²[SR²(i₁,i₂)] = 4S₀ + σ⁴/n², showing quadratic noise dependence

---

## Limitations and Caveats

- **Simplified transit model**: Assumes instantaneous ingress/egress and two discrete flux levels; does not account for gradual brightness changes during transit entry/exit

- **Orbital mechanics ignored**: Does not include planetary orbit variations, eccentricity effects, or transit timing variations; assumes strictly periodic behavior

- **SNR requirement**: Minimum effective SNR of approximately 6 needed for significant detection; signals with lower SNR may be missed

- **Bin size sensitivity**: Performance depends critically on choice of number of bins m; too few bins yield unstable SDE, too many introduce noise fluctuations

- **Computational range**: Maximum useful transit length is constrained by stellar and planetary parameters; for HD 209456, only a few percent of orbital period

- **Two-level assumption**: Real transits have continuous flux changes during ingress/egress and may show starspots, activity, or other variations not captured by box model

---

## Connections to Other Work

- References Kepler's laws and transit photometry theory from Deming, Brown & Charbonneau, and others

- Relates to HST exoplanet transit observations (Gilliland et al. 2000) where signal detection was previously limited by noise levels

- Builds on traditional period-search methods (Deeming 1975, Jurkevich 1971) with specific optimization for transit detection

- Compares modern alternatives: W-R spectral method, L-K periodogram variants, DFT/Fourier approaches used in MACHO and other surveys

- Motivates need for efficient algorithms as exoplanet search programs scale to thousands of stars

---

## Open Questions / Future Work

- **Improving transit model**: Incorporating realistic ingress/egress profiles and allowing variable transit shapes could improve detection of grazing or eccentric transits

- **Stellar activity**: Developing methods to distinguish periodic transit signals from rotationally-modulated starspot activity

- **Orbital refinement**: Once transits detected, recovering detailed planetary parameters (mass, eccentricity, orbit orientation) requires more sophisticated light curve fitting

- **Harmonic content**: Understanding how harmonic signals (as seen in DFT/FLS methods) could improve period identification for certain transit geometries

- **Multi-frequency analysis**: Whether combining BLS with Fourier approaches using multiple harmonics yields detection gains

---

## Relevance to RV/Transit Research

**High relevance to exoplanet survey strategies:**

- Core algorithm for automated periodic signal detection in photometric time series, fundamental to space missions (Kepler, TESS) and ground-based surveys

- Enables efficient scanning of large datasets for transit candidates before detailed follow-up observations (radial velocity confirmation, spectroscopy)

- Provides statistical framework for understanding detection limits and false positive rates in transit surveys

- Justifies minimum SNR thresholds needed for reliable detections (~6 effective SNR), informing observational requirements for future missions

- Computational efficiency critical for real-time or near-real-time processing of streaming photometric data from survey instruments

- Algorithm's robustness to noise characteristics makes it applicable to diverse photometric sources (space telescopes, ground-based, small aperture surveys)

---

## Detailed Section Notes

### Section 1: Introduction & Overview
- Box-fitting algorithm designed specifically for periodic transit detection in stellar photometry
- Motivation: Need for efficient, reliable methods to detect weak periodic signals in presence of Gaussian noise
- Two-level flux model appropriate for exoplanet transits: out-of-transit brightness and constant reduced brightness during transit
- Key advantage over generic period-search: uses assumed transit shape, improving detection efficiency

### Section 2: Algorithm Description
- Input: Folded time series at trial period with phase 0-1 normalized
- Step 1: Divide phase into m bins (typically 20-500)
- Step 2: For each possible transit start time and duration, compute average flux in transit vs out-of-transit
- Step 3: Calculate signal response (SR) as normalized flux difference
- Step 4: Compute SDE as peak SR relative to noise statistics
- Output: SDE spectrum showing significance peaks at true period and harmonics

### Section 3: Statistical Analysis
- **Probability distributions**: PDFs of SDE under noise-only conditions determined empirically using Monte Carlo simulations
- PDF depends only on number of trial frequencies tested, independent of data length or bin count (under large sample approximation)
- Theoretical PDF derived assuming pure Gaussian noise and independent samples
- Empirical fit to power law functional form enables quick threshold determination without running simulations
- Critical finding: effective SNR (α) determines separation between signal and noise-dominated regimes

### Section 4: Performance Comparisons
- **W-R method (Welch-Reber)**: Spectral approach using squared differences; produces wider transition region between noise and signal; higher baseline SDE makes discrimination harder
- **L-K method (Lomb-Komberg)**: Periodogram variant; fails at low SNR; improves only at high SNR; requires 500 bins for reasonable performance; poor for short transits
- **DFT (Discrete Fourier)**: Generic frequency analysis; shows poor harmonic identification for short-duration signals; significant noise floor even in noiseless case; execution time driven by data point count
- **FLS (Fourier Least Squares)**: Multifrequency fit using 10 components; marginal improvement in SDE (~0.5 units) versus BLS; requires order-of-magnitude more computation
- **Conclusion**: BLS most efficient for transit-type signals; other methods either worse sensitivity or much slower computation

### Section 5: Practical Considerations
- **Transit length range**: [0.01, 0.10] in fractional period covers typical exoplanet systems
- **Bin number optimization**: Balance between SDE stability and noise floor determines optimal m (~20-200 range)
- **Execution time scaling**: Linear in both number of trial frequencies and data points; sub-second to multi-second for typical surveys
- **SNR requirement**: Effective SNR must exceed ~6 for statistically significant detection; corresponds to transit depth times sqrt(number of transits observed)
- **Maximum transit duration**: Can be estimated from stellar and planetary parameters before search; reduces computational load by limiting phase search space

### Section 6: Conclusions
- BLS algorithm provides efficient, statistically sound approach to periodic transit detection
- Outperforms competing methods across wide range of signal characteristics
- Particularly suited for automated exoplanet surveys where computational efficiency and detection reliability are critical
- Effectiveness depends on achieving sufficient effective SNR; requirement should guide observational strategy design
- Two-level model adequate for detection but detection should be followed by detailed light curve analysis for parameter refinement
