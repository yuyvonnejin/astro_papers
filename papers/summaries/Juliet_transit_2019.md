# JULIET: A Versatile Modeling Framework for Transiting Exoplanetary Systems

**Authors**: N. Espinoza, D. Kossakowski, R. Brahm
**Year**: 2019
**Journal/Source**: Monthly Notices of the Royal Astronomical Society (MNRAS)
**Pages**: 1-23
**PDF**: papers/Juliet_transit_2019.pdf

---

## What This Paper Does

JULIET is a robust, open-source modeling toolkit for analyzing transiting and non-transiting exoplanetary systems. The software enables simultaneous fitting of photometric and radial-velocity (RV) data using nested sampling algorithms, providing statistically rigorous parameter estimation and model comparison capabilities. The code handles multiple instruments, Gaussian processes (GPs) for stellar activity modeling, and planetary systems of arbitrary complexity.

**Key innovation**: Unified framework combining transit, RV, and photometric systematics analysis in single coherent model with proper uncertainty quantification via Bayesian inference.

---

## Key Methods and Techniques

### Bayesian Inference Framework
- Nested sampling for parameter estimation and model evidence calculation
- Uses `MultiNest` and `dynesty` algorithms for evidence computation
- Provides both posterior distributions and Bayes factors for model comparison

### Gaussian Processes (GPs)
- Models stellar activity and instrumental systematics
- Implements exponential, squared-exponential, and Matern kernels
- GP parameters can be shared across instruments or fitted independently
- Enables flexible treatment of correlated noise in photometry

### Transit Modeling
- Analytic transit light curves for circular and eccentric orbits
- Parametrizations: (r₁, r₂) for impact parameter; (b, ρ) for stellar density
- Automatic conversion between parametrization schemes
- Accounts for dilution factors in multi-instrument observations

### Radial-Velocity Analysis
- Handles multiple RV instruments with independent systematic velocities
- Jitter terms for each instrument to account for stellar activity
- Supports long-term trends and quasi-periodic variations

### Photometric Systematics
- Automatic detrending using instrument-specific trends
- First and second-order polynomial fits available
- Quadratic limb-darkening parametrization with flexible constraints

---

## Main Results

Paper demonstrates JULIET through real-world application to **K2-32 multi-planet system**:

### K2-32 System Analysis
- **4 transiting planets** analyzed jointly with photometry and RV data
- **29 free parameters** + Gaussian process component fitted simultaneously
- Successfully recovered transit parameters for K2-32b, K2-32c, K2-32d with precision matching published values
- RV analysis reveals stellar activity signals across 3 instruments (HIRES, HARPS, PFS)
- Demonstrates computational efficiency: ~minutes to tens of minutes per analysis depending on complexity

### Key Demonstrations
1. **Multi-instrument capability**: Joint modeling of K2 photometry with 3 independent RV datasets
2. **Model comparison**: Uses Bayes factors to select optimal GP kernels
3. **Statistical rigor**: Proper error propagation through all parameters

---

## Key Equations and Formulas

### Transit Parametrization Transformation
Converting between impact parameter plane (r₁, r₂) and density plane (b, ρ):

For circular orbits:
- b = (r₁ + r₂)/2 × √[(1 + pρ)/(1 - pρ)]
- ρ = impact parameter from transit geometry

### GP Kernels Implemented
1. **Exponential**: K(Δt) = σ² × exp(-|Δt|/τ)
2. **Squared-exponential**: K(Δt) = σ² × exp(-Δt²/τ²)
3. **Matern**: Various orders for flexible stellar noise modeling

### Limb-Darkening
- Quadratic parametrization: u₁, u₂ coefficients with physical constraints
- Optional quadratic limb-darkening terms via `batman` library

### Dilution Factor
- Accounts for unresolved stellar companions: D_K2 = [1 + (F_other/F_target)]⁻¹

---

## Limitations and Caveats

### Computational Constraints
- Runtime scales with problem dimensionality (~20 dims → several hours convergence)
- K2-140h system analysis required 11 hours (multinest with 10 cores)
- User should expect order of minutes to hours depending on:
  - Number of parameters (planets, instruments, GP orders)
  - Number of data points
  - Instrument complexity

### Modeling Assumptions
- Assumes circular orbits by default (eccentric orbit parameters available but add dimensions)
- GP fitting assumes stationarity of stellar activity
- First-order polynomial systematics may inadequate for complex instrumental trends
- Limb-darkening coefficients fixed unless fitted

### Data Requirements
- Joint photometry + RV fits more constraining than transit-only
- Single-instrument, single-planet systems much faster (~tens of minutes)
- Large numbers of GPs can lead to parameter correlation issues

### Validation Gaps
- Paper tests on synthetic and K2 data; limited ground-based photometry examples
- Scalability to >5 planets not extensively tested
- Secondary eclipse and phase variation modeling not included

---

## Connections to Other Work

### Related Codes/Methods
- **batman** (Kreidberg 2015): Transit light-curve computation
- **MultiNest** (Feroz et al. 2009): Nested sampling implementation
- **dynesty** (Speagle 2019): Alternative nested sampling algorithm
- **EXOFASTv2** (Eastman 2017): Competing exoplanet analysis framework
- **STARRY** (Luger et al. 2018): Photometric modeling with stellar features

### Applications to Published Systems
- Builds on methodology from K2-140 analysis (Pettigura et al. 2018)
- Extends analysis of K2-32 system originally published by Petigura et al. (2017)
- Incorporates limb-darkening updates from Espinoza (2018)

### Stellar Activity Modeling
- GP approach follows Foreman-Mackey et al. (2017) framework
- Improves on traditional polynomial detrending used in earlier K2 papers
- Enables flexible quasi-periodic stellar rotation signals

---

## Open Questions / Future Work

### Authors' Planned Developments
1. **Secondary eclipses**: Support for thermal emission and phase variations
2. **Higher-order GP kernels**: Additional kernel implementations for improved flexibility
3. **Documentation expansion**: Full API documentation published online
4. **Alternative sampling methods**: Integration of other nested sampling approaches

### Research Opportunities
- Systematic comparison of GP kernels across large exoplanet datasets
- Application to TESS photometry with higher precision requirements
- Multi-wavelength simultaneous fitting (UV/optical/IR)
- Eccentric orbit analysis for dynamically active systems
- Integration with dynamical modeling for multi-planet systems

### Technical Improvements Noted
- Speed optimization for large parameter spaces
- Parallelization strategies via `dynesty` multi-threading
- Memory optimization for long photometric time-series

---

## Relevance to RV/Transit Research

### High Relevance Factors
1. **Unified framework**: First open-source code enabling joint RV + transit analysis with proper Bayesian inference
2. **RV jitter modeling**: Sophisticated handling of stellar activity in RV data through instrument-specific terms
3. **Multi-instrument support**: Essential capability for modern exoplanet surveys combining ground and space data
4. **Statistical rigor**: Model comparison via Bayes factors enables data-driven decisions on complexity

### Direct Applications
- **Characterization of small planets**: Transit depth + RV amplitude constrains composition
- **Planet mass-radius relations**: Simultaneous M, R determination with proper error propagation
- **Stellar activity effects**: Disentangles planetary signals from rotational modulation
- **Multi-planet dynamics**: Joint analysis constrains mutual orbital configurations
- **TESS follow-up**: Combines TESS photometry with ground-based RV confirmation

### Survey Synergies
- **K2 mission**: Demonstrated on K2-32 system with follow-up RV data
- **TESS era**: Designed for rapid characterization of TESS candidates
- **High-resolution spectroscopy**: Integrates HIRES, HARPS, PFS, other RV instruments
- **Direct imaging**: Can model planets with both transit and RV constraints

---

## Detailed Section Notes

### Introduction (Section 1)
Establishes gap in available tools: need for unified framework combining photometry + RV analysis with proper Bayesian model comparison. Existing codes either focused on transits alone or RV alone, creating inconsistencies in joint analyses. JULIET addresses this through single coherent statistical framework.

### Modeling Framework (Section 2)

#### Transit Models (2.1)
- Implements analytic transit light curves (no numerical integration)
- Handles circular and eccentric orbits via parametrizations:
  - **Impact parameter space (r₁, r₂)**: Normalized transit + light curve shape
  - **Density space (b, ρ)**: Impact parameter + stellar density for RV synergy
- Automatic transformation between parametrizations
- Supports limb-darkening (quadratic), dilution factors, per-instrument normalization

#### RV Models (2.2)
- Linear velocity trends for long-term systematics
- Per-instrument systematic velocities and jitter terms
- Keplerian orbits for individual planets
- Full orbital parameter set: P, M sin i, e, ω, tp (period, mass, eccentricity, argument of periapsis, reference time)

#### GP Framework (2.3)
- Treats correlated stellar activity and instrumental systematics
- Three kernel options: exponential, squared-exponential, Matern
- GP amplitude and timescale fitted or fixed based on priors
- Can be applied to photometry, RV, or both

#### Nested Sampling (2.4)
- Uses `MultiNest` for evidence computation enabling Bayes factors
- Alternative: `dynesty` for dynamic nested sampling
- Provides posterior samples for parameter estimation
- Computes model evidence for hypothesis testing

### Application to K2-32 (Section 3)

#### System Setup
- 4 transiting planets (K2-32b, c, d, e; formerly b, c, d)
- K2 photometry (~600 data points across multiple sectors)
- 3 RV datasets: HIRES (29 points), HARPS (20 points), PFS (19 points)
- 29 free parameters in full model

#### Priors
- Stellar density N(2094, 82) kg/m³ [Espinoza 2018]
- Periods from prior photometric analysis with small margins
- Impact parameters uniform on physical range
- Eccentricity: uniform or bounded based on orbital stability
- RV systematics: broad uninformative priors

#### Analysis Details
- **GPs selected via Bayes factors**: Compared exponential vs squared-exponential kernels
- **Convergence**: ~29,000 iterations to reach target evidence precision
- **Computation time**: ~1 hour on standard laptop for full system
- **Validation**: Recovered parameters match published values (Pettigura et al. 2017)

#### Results (Table 10)
All posterior parameters reported at 68% credibility intervals, including:
- Planetary radii: 1.5-3.2 R⊕ range
- Orbital periods: 8.99 to 31.7 days
- RV amplitudes: systematics range ±2-4 m/s
- K2 photometric noise characteristics

### Performance Characteristics (Section 4)

#### Speed Benchmarks
| System | Parameters | Time |
|--------|-----------|------|
| Single planet, 1 instrument | ~10 | ~10 minutes |
| K2-32 (4 planets, 3 RV sets) | 29 + GP | ~1 hour |
| K2-140h (complex systematics) | ~32 | ~11 hours |

#### Scalability Notes
- Convergence strongly depends on dimensionality
- ~20+ parameters: several hours expected
- Multi-threading via `dynesty` improves performance
- Memory requirements modest for standard datasets

#### Code Architecture
- Python-based with C/Fortran backends (via dependencies)
- Integration with `batman` for transit computation
- MultiNest/dynesty as sampling backends
- Open-source with documentation available online

### Conclusions (Section 5)

JULIET represents major advancement in exoplanet characterization methodology:

**Core Achievements**:
1. First fully open-source, unified code for joint photometry + RV analysis
2. Proper Bayesian framework with model comparison capabilities
3. Flexible enough for simple systems through complex multi-planet configurations
4. Ready for TESS era with ability to handle multiple instruments and GPs

**Future Directions**: Secondary eclipses, additional GP kernels, performance optimization, broader stellar characterization tools (STARRY, `spiderman` integration).

**Broader Impact**: Democratizes sophisticated exoplanet analysis; enables consistent statistical comparison across datasets; validates methodology on K2-32 system.

---

## Key Takeaways for Mobile Reading

- **Tool**: JULIET software for fitting transits + RVs simultaneously
- **Strength**: Proper Bayesian inference with model comparison (Bayes factors)
- **Speed**: Minutes to hours depending on complexity
- **Innovation**: First unified open-source framework for combined analysis
- **Demo**: Applied to K2-32 (4 planets, 3 RV instruments) successfully
- **Use case**: TESS discoveries, K2 follow-up, characterization surveys
- **Status**: Production-ready, documented, actively supported
