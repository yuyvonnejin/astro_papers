# Exoplanet Detection with Radial Velocities: A Review of Statistical Methods

**Authors**: Nathan C. Hara, Eric B. Ford
**Year**: 2023
**Journal/Source**: arXiv (published August 2023)
**Pages**: 36 pages + supplemental appendix
**PDF**: papers/statistical_RV.pdf

---

## What This Paper Does

This is a comprehensive review of statistical methods used to detect and characterize exoplanets via radial velocity (RV) measurements. The authors decompose the RV data analysis problem into three interconnected steps: (a) reducing spectra to RV time series, (b) modeling nuisance signals (stellar variability), and (c) detecting planets and estimating orbital parameters. Rather than prescribing a single "best" method, the paper presents the landscape of available techniques, their trade-offs, and current best practices for validating results.

---

## Key Methods and Techniques

### Spectral Reduction Methods
- **Cross-correlation function (CCF)**: Measures RV by correlating observed spectra with a template
- **Template matching**: Uses Taylor expansion of spectrum as function of velocity
- **Forward modeling**: Builds forward model of spectrum including Doppler shifts, transmission profiles, and instrument response

### Nuisance Signal Estimation
**Extraction-based approaches:**
- Line-by-line analysis of spectral features
- Fitting Gaussian distributions to absorption lines
- Analysis of cross-correlation asymmetry and width
- Measurement of magnetic activity indicators (log R'_HK, S-index, H-alpha line)

**Variability indicator time series:**
- Cross-correlation function autocorrelation analysis with PCA
- Stellar variability indicators derived from CCF properties
- Gaussian process regression for continuous variability models
- Neural networks and supervised learning methods (de Beurs et al. 2022)

**Spectral time series methods:**
- PCA on time-ordered spectra (Jones et al. 2022)
- Doppler-constrained PCA (Bedell et al. 2019)
- Computationally efficient simultaneous modeling of stellar and telluric variability

### Planet Detection Methods
**Periodogram-based approaches:**
- Lomb-Scargle periodogram: Tests for periodic signals via likelihood ratio
- False Alarm Probability (FAP) calculation: Conservative approach based on extreme value statistics
- Keplerain/multi-frequency periodograms for high-eccentricity planets
- Generalized periodograms with linear models and non-stationary Gaussian noise

**Bayesian model comparison:**
- Bayes factors comparing n-planet vs. (n+1)-planet models
- Marginal likelihood computation via MCMC, Laplace approximation, and nested sampling
- Evidence computation challenging; methods show discrepancies up to 100-10^8 for different models
- Posterior distributions for orbital parameter estimation

---

## Main Results

### Statistical Framework
The core inference problem decomposes as:
- p(θ, η | D) ∝ p(θ, η | RV) × likelihood weighting by prior
- RV(t) = RV_planets(t) + RV_stellar(t) + measurement noise
- Three-step analysis: spectral reduction → nuisance modeling → planet detection

### Key Findings from Literature Review
1. **Stellar Variability Impact**: Stellar activity (spots, faculae, granulation, convection) introduces correlated noise limiting planet detection sensitivity

2. **Dimension Reduction Effectiveness**:
   - Principal component analysis of spectra requires only 6-13 basis vectors for solar observations
   - Many spectral indicators show weak correlation with RV contamination

3. **Model Disagreement**: Different methods yield significantly different RV_contam estimates despite reducing RMS scatter similarly (Zhao et al. 2022)

4. **Comparative Methods Performance**:
   - SCALPELS, linear regression on CCFs, and neural networks substantially reduce solar RV variability
   - No single method dominates across all stellar types and instruments
   - Trade-offs between speed, accuracy, and interpretability

5. **Sun as Laboratory**:
   - HARPS-N and NEID observations of the Sun provide calibration data
   - Cross-validation possible; can evaluate RV_contam predictions against known solar velocity

### Validation Recommendations
The authors recommend three complementary approaches:
1. **Bayesian model comparison**: Comparing stellar activity + instrument models for ambiguous detections
2. **Cross-validation**: Testing prediction accuracy on held-out observations
3. **Planet injection-recovery tests**: Injecting synthetic planets and analyzing recovery rates to compute false detection rates

---

## Key Equations and Formulas

**Basic RV model:**
- RV(t) = RV(t) + RV_contain(t) + ε(t)  [Eq. 17-18]

**Spectral RV extraction (template matching approximation):**
- f(λ) ≈ f₀(λ) + (RV/c) × d f₀/d log λ (λ)  [Eq. 15]

**Forward modeling:**
- f(λ') = [f₀(λ^bc) + (RV/c) × d f₀/d log λ (λ^bc)] × T(λ') × IP(λ')  [Eq. 16]

**Bayes formula (posterior):**
- p(θ, η | RV) = [p(RV | θ, η) × p(θ) × p(η)] / p(RV)  [Eq. 20]

**Likelihood (Gaussian):**
- L = exp[-½ Σ(y - g(t,θ,η))² / σ²ᵢ] / √[(2π)^N |V(η)|]  [Eq. 21]

**Periodogram (Lomb-Scargle):**
- P(ω) = max p(y | θ_κ) - max p(y | θ_H₀)  [Eq. 29]

**False Alarm Probability:**
- FAP = p(max P(ω) > P_d | H₀)  [Eq. 30]

**Keplerain orbital elements:**
- cos ν = (cos E - e)/(1 - e cos E), sin ν = √(1-e²) sin E/(1 - e cos E)  [Eq. 24-25]
- E - e sin E = M₀ + (2π/P) t  [Eq. 26]

---

## Limitations and Caveats

### Methodological Uncertainties
- **No ground truth**: Different reduction/nuisance modeling methods yield different planet detections
- **Bayesian model comparison challenges**: Bayes factors extremely sensitive to prior specification; methods can disagree by many orders of magnitude
- **Convergence issues**: MCMC and nested sampling require careful convergence checking across multiple independent runs

### Stellar Variability Challenges
- **Complex physical processes**: Spots, faculae, granulation, convection, acoustic oscillations, meridional winds all affect RV
- **Timescale separation**: Stellar processes operate on multiple timescales (minutes to years), sometimes overlapping planet orbital periods
- **Color-dependent effects**: Stellar activity indicators affect different spectral lines differently depending on wavelength (Thompson et al. 2017)

### Data Constraints
- **Limited solar observations**: Sun's RV variability incompletely characterized; improved measurements from HARPS-N, NEID, NIRPS needed
- **Instrument systematics**: Different instruments introduce different systematic errors; methods validated on one instrument may not generalize
- **Observational bias**: Longer integration times suppress photon noise but increase stellar activity contamination

### Validation Limitations
- **Planet injection bias**: Synthetic signal injection may not capture all realistic contaminating effects
- **Cross-validation issues**: Stellar activity timescales can undermine traditional train/test splits
- **False confidence labels**: Labeling signals as "confident" detections without rigorous false positive analysis risks systematic bias

---

## Connections to Other Work

### Related Review Literature
- Cegla (2019): Stellar effects on RV measurements
- Meunier (2021): Comprehensive stellar activity review

### Exoplanet Detection Programs Referenced
- HARPS: High-resolution spectrograph (ESO)
- ESPRESSO: Ultra-high precision instrument (ESO)
- NEID, NIRPS: Next-generation high-resolution spectrographs
- EXPRESS Stellar Signals Project: Multiple methods tested on four stars (Zhao et al. 2022)

### Related Detection Methods
- Transit spectroscopy: Complements RV for characterization
- Transit timing variations: Independent method for multi-planet systems
- Astrometry: Complementary technique for massive planets
- Direct imaging: For wide separation companions

---

## Open Questions / Future Work

### Critical Research Needs
1. **Validation framework**: How to validate choices for reduction and modeling (step a and b) as effective tools for detecting/characterizing low-mass planets in presence of stellar variability

2. **Cross-validation procedures**: Developing robust validation methods when stellar activity timescales overlap with planetary signal timescales

3. **Sun observations**: Leverage Sun as laboratory with high-precision spectroscopy to understand RV_contam predictions and refine stellar activity models

4. **Earth-twin detection**: Developing techniques specifically optimized for detecting Earth-mass planets around Sun-like stars where stellar variability dominates signal

5. **Multi-instrument comparisons**: Large ensemble of simulated and real observations needed to disdisentangle solar RV variations due to stellar vs. instrumental effects, and refine methods

6. **Physics-informed models**: Data-driven vs. physics-driven approaches; combining mechanistic stellar models with flexible empirical components

### Computational Challenges
- Nested sampling and MCMC methods require substantial computational resources; computational demands increase with model complexity
- Trade-off between precision and speed in periodogram computation
- Scalability to large spectroscopic surveys

---

## Relevance to RV/Transit Research

**High direct relevance for:**
- Exoplanet detection and characterization using ground-based RV surveys
- Mission planning and follow-up strategy for transit-detected exoplanets
- Understanding stellar activity as limit to detecting Earth-mass planets
- Improving precision for multi-planet system characterization
- Optimizing observation strategies for RV surveys

**Immediate applications:**
- Next-generation spectrographs (NIRPS, ESPRESSO follow-up) require robust statistical methods
- Sun-as-a-star observations validate contaminant models
- Bayesian model comparison provides framework for confident planet claims
- Periodogram FAP calculations enable reproducible detection thresholds

---

## Detailed Section Notes

### Section 2: RV Fundamentals
- RV measured as Doppler shift from spectra or optical fibers
- Three noise sources: photon noise, stellar activity/variability, instrument systematics
- Barycentric correction essential for relating measurements to inertial frame

### Section 3: Three-Step Analysis Decomposition
Core workflow separates spectral reduction (obtaining RV time series), nuisance modeling (characterizing stellar variability), and planet detection/characterization into logically distinct steps.

### Section 4: Spectral Reduction (Early Processing)
Details calibration, wavelength solution, and detector processing from raw 2D detector images to 1D spectra. Challenges include instrumental drift, flat-fielding, scattered light, and Earth's atmosphere absorption effects.

### Section 5: From Spectra to RV and Indicators
Three extraction approaches: (1) Cross-correlation with template spectrum, (2) Template matching with forward models, (3) Direct spectral fitting. Different methods can yield different results.

### Section 6: Nuisance Signal Estimation
Most technically complex step. Covers: extraction from individual spectra (6.2.1), stellar variability indicators using CCF analysis and machine learning (6.2.2), and time series spectral methods (6.2.3).

### Section 7: Conclusion and Future Directions
Emphasizes critical importance of validation, especially for distinguishing stellar signals from planetary signals. Recommends multi-pronged approach: Bayesian model comparison, cross-validation, and planet injection-recovery tests.

### Appendix A: Formal Definitions
Provides mathematical formalism for RV measurement, likelihood function, and statistical framework underlying detection methods.

### Appendix B: Understanding Stellar Signals
Extensive discussion of stellar physics affecting RV: spots, faculae, granulation, convection, acoustic oscillations, meridional winds. Illustrates with Solar Dynamics Observatory images and simulations.

### Appendix C: Periodograms
Details Lomb-Scargle periodogram, false alarm probability, Bayesian periodograms, and extensions for eccentricity detection.

### Appendix D: Bayesian Model Comparison
Discusses computational challenges in computing Bayesian evidence and marginal likelihoods. Documents significant discrepancies between methods in data challenge.

### Appendix E: Priors and Likelihoods
Specifies recommended prior distributions for orbital parameters based on astrophysical considerations and statistical principles. Discusses likelihood function formulation for various RV models.

---

**Summary**: This comprehensive review provides practitioners with an assessment of statistical methods across the full RV data analysis pipeline. Key takeaway: no single method dominates; careful validation via multiple approaches is essential for confident exoplanet detection in presence of stellar variability.
