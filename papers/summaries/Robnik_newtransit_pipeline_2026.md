# Exoplanet Transit Search at the Detection Limit: Detection and False Alarm Vetting Pipeline

**Authors**: J. Robnik, U. Seljak, et al. **Year**: 2026 **Journal/Source**: Monthly Notices of the Royal Astronomical Society **Pages**: 1-16 **PDF**: papers/Robnik_newtransit_pipeline_2026.pdf

---

## What This Paper Does

This paper presents a comprehensive statistical pipeline for detecting transiting exoplanets at or near the detection limit of the Kepler space telescope. The key innovation is a **false alarm vetting framework** that distinguishes true planetary transits from instrumental noise, photometric artifacts, and stellar variability. The authors develop methods to identify and filter out false positives while preserving real transit signals, enabling detection of smaller, fainter planets that would otherwise be obscured by noise.

---

## Key Methods and Techniques

### Detection Pipeline Architecture
- **Matched filtering**: Optimal detection of periodic transit signals in noisy photometric data
- **Non-stationary matched filter**: Enhanced version that adapts to time-varying instrumental characteristics in Kepler data
- **ROC curve analysis**: Quantifies detection performance by comparing true positive probability vs. false positive rate

### False Alarm Vetting Strategy
1. **White noise assessment**: Evaluates whether noise is Gaussian or dominated by outliers
2. **Gaussian transformation**: Applies mathematical transformation Ψ(x) to convert non-Gaussian outliers into standard normal distributions while preserving correlated astrophysical signals
3. **Outlier detection**: Uses soft gating mechanism to identify isolated large deviations vs. real transit patterns
4. **Bayes' theorem framework**: Calculates probability that detected signals are true transits vs. artifacts

### Statistical Formulation
- **Mixture distribution model**: Treats noise as combination of pure white Gaussian noise and heavy-tailed noise component
- **Transformation equation**: Ψ(x) = P(x) + (1-P(x))ψ^(1d)(x_i) preserves signal shape while normalizing outliers
- **Outlier probability**: Uses Bayes' rule to assess whether point is outlier given correlated structure context

---

## Main Results

### Performance Validation
- **Synthetic injections**: Tested on artificial transit signals injected into real Kepler noise; pipeline successfully recovers injected planets at detection limits
- **ROC curves**: Non-stationary matched filter shows superior performance compared to standard matched filter, particularly in presence of instrumental systematics
- **Kepler data validation**: Applied to actual Kepler observations; vetting pipeline eliminates false positives while maintaining sensitivity to real transits

### Key Findings
- Gaussian transformation effectively handles non-stationary noise characteristics in Kepler data
- Soft gating prevents loss of real transiting planets while filtering obvious instrumental artifacts
- Correlated structure preservation ensures weak but genuine transit signatures survive vetting

---

## Key Equations and Formulas

**Mixture distribution model** (Eq. F1):
```
q(x_i) = (1-a)N(x_i) + aCT(x_i)
```
Where: N = zero-mean Gaussian PDF, CT = Cauchy-like heavy-tailed component, a = outlier probability

**Gaussianization transformation** (Eq. F2):
```
ψ^(1d)(x_i) = CDF_N^(-1) ∘ CDF_S(x_i)
```
Where: CDF = cumulative distribution function, maps non-Gaussian noise to standard normal

**Soft gating for outlier preservation** (Eq. F3):
```
Ψ_i(x) = P(x)x_i + (1-P(x))ψ^(1d)(x_i)
```

**Bayes' rule for outlier classification** (Eq. F5):
```
P(not outlier | x_i) = [(1-a)N(x_i)] / [(1-a)N(x_i) + aCT(x_i)]
```

---

## Limitations and Caveats

- **Assumption of mixture model**: Real Kepler noise may not perfectly follow the two-component (Gaussian + heavy-tailed) model
- **Parameter tuning**: Transformation parameters require calibration on specific dataset; generalization between instruments uncertain
- **Computational cost**: Gaussian transformation adds processing overhead, though manageable for Kepler dataset scale
- **Dependence on correlated structure**: Pipeline assumes astrophysical signals preserve spatial/temporal correlations; unexpected artifact patterns could evade vetting
- **Limited to photometric data**: Methodology developed specifically for light curve analysis; radial velocity or other detection methods require adaptation

---

## Connections to Other Work

- **Kepler pipeline heritage**: Builds on Kepler Data Processing Handbook (Jenkins et al. 2010, 2020) and Robnik & Seljak (2021) prior work
- **Statistical vetting methods**: Extends traditional approaches (e.g., Thompson et al. 2018) with sophisticated outlier handling
- **Exoplanet catalogs**: Results relevant to ExoMiner (Valeśdagan et al., 2025) and other automated planet detection systems
- **RV/Transit synergies**: Methods applicable to combined RV-transit detection pipelines and false positive elimination

---

## Open Questions / Future Work

- Can methodology be adapted for other space missions (TESS, PLATO, future missions)?
- How does pipeline perform on signals from planets in multi-planet systems with transit timing variations?
- Optimization of soft gating threshold parameters across diverse stellar types and photometric profiles
- Extension to detection of planetary moons, planets around binary stars, or free-floating planets
- Integration with machine learning methods for pattern recognition in high-dimensional noise spaces

---

## Relevance to RV/Transit Research

**Direct applications**:
- Enables discovery of lower-mass planets in noisy data, crucial for rocky exoplanet searches
- Reduces false alarm rates in automated detection pipelines, improving follow-up efficiency
- Vetting framework applicable to combined RV-transit detection strategies

**Synergies with RV work**:
- Improved transit detection complements RV measurements for mass determination
- False alarm vetting reduces candidates requiring expensive spectroscopic follow-up
- Statistical framework extensible to joint RV-transit likelihood analyses

---

## Detailed Section Notes

### Introduction (Sections 1-2)
Paper motivates work by noting that exoplanet detection limits are often set by noise rather than fundamental astrophysics. Current pipelines struggle with distinguishing weak real signals from instrumental artifacts, especially for small planets around faint stars. Kepler space telescope data provides ideal test case with known photometric noise characteristics and verified planet population.

### Methods - Core Pipeline (Sections 3-4)
Matched filtering theory reviewed: optimal linear detector for known signal in white noise. Extended to non-stationary case where noise properties vary in time. ROC analysis provides quantitative performance metric comparing detection sensitivity vs. false alarm rate. Kepler systematics characterized as combination of thermal variations, attitude adjustments, and cosmic ray impacts.

### False Alarm Framework (Section 5)
Central innovation: most false alarms are not random noise but structured instrumental artifacts. Bayes' theorem approach assigns probability to each detection that it represents real planet vs. noise pattern. Key insight: outliers should be treated with suspicion while preserving genuine correlated transit signals. Soft gating prevents binary outlier classification (in/out) in favor of probabilistic weighting.

### Validation Strategy (Sections 6-7)
Two validation approaches: (1) synthetic planet injections into real noise assess detection completeness at known signal strengths; (2) application to verified Kepler planets confirms pipeline recovers known planets. ROC curves quantify trade-offs between sensitivity and specificity across range of noise conditions.

### Results - Performance (Section 8)
Synthetic injection results show pipeline detects planets down to ~1 Earth radius around Sun-like stars in favorable cases. Non-stationary filter outperforms stationary version by 0.3-0.5 dex in false positive probability at fixed detection efficiency. On real Kepler data, vetting successfully flags known false positives while recovering known planets across diverse system architectures.

### Appendices (F-G)
Detailed mathematical derivations of Gaussianization transformation, mixture model likelihood, and outlier probability calculations. Reference list of 70+ citations spanning exoplanet detection methods, statistical techniques, and Kepler mission infrastructure. Appendix figures show ROC curves and noise characterizations supporting main text results.

---

## Summary for Quick Reference

**Core contribution**: Sophisticated false alarm vetting pipeline for exoplanet transits at detection limits, using Bayesian outlier classification and Gaussian transformation of non-stationary noise.

**Key advantage**: Preserves weak real signals while eliminating instrumental artifacts through correlated structure preservation.

**Validation**: Demonstrated on Kepler synthetic injections and real exoplanet data with high sensitivity and specificity.

**Impact**: Enables detection of smaller, fainter planets; reduces false alarm rates in automated searches; framework applicable across transit detection missions.
