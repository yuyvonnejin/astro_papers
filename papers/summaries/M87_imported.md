# First M87 Event Horizon Telescope Results: The Shadow of the Supermassive Black Hole

**Authors**: Event Horizon Telescope Collaboration
**Year**: 2019
**Journal/Source**: The Astrophysical Journal Letters
**Pages**: 17
**PDF**: papers/M87_imported.pdf

---

## What This Paper Does

This landmark paper presents the first direct visual evidence of a black hole—the supermassive black hole at the center of the nearby elliptical galaxy M87 (Messier 87). Using a globally distributed array of radio telescopes operating at millimeter wavelengths (Event Horizon Telescope, or EHT), the collaboration produced the first image of a black hole's shadow. The observation confirms Einstein's general relativity predictions about black hole appearance and provides new constraints on black hole parameters including mass and spin.

---

## Key Methods and Techniques

**Observational Technique (VLBI)**
- Very Long Baseline Interferometry combining signals from 8 radio telescopes across Earth
- Operating frequency: 230 GHz (1.3 mm wavelength)
- Angular resolution: ~20 microarcseconds (equivalent to viewing a coin on the Moon)
- Effective aperture diameter: ~10,000 km
- Observations conducted over multiple nights in April 2017

**Data Reduction & Calibration**
- Complex calibration of instrumental and atmospheric effects
- Multiple imaging algorithms applied independently to verify robustness
- Four distinct imaging pipelines (CLEAN, Regularized Maximum Entropy, etc.)
- Conservative approach with multiple validation methods

**Parameter Estimation**
- Measurement of black hole shadow size and morphology
- Comparison with general relativistic magnetohydrodynamic (GRMHD) simulations
- Fitting to theoretical predictions for different spins and inclination angles

---

## Main Results

**Direct Image of Black Hole Shadow**
- Detected: Bright, asymmetric ring structure surrounding dark central region
- Ring diameter: ~42 microarcseconds (~5.1 Schwarzschild radii)
- Shadow consistent with general relativity predictions for 6.5 ± 0.7 billion solar mass black hole
- Asymmetry reflects Doppler boosting from relativistic rotation

**Black Hole Parameters**
- Mass: M = (6.5 ± 0.7) × 10⁹ M☉
- Spin parameter: Consistent with high spin (a* ≈ 0.9 ± 0.1), though moderate spins also viable
- Inclination: ~17° from line of sight (nearly face-on)

**Image Properties**
- Bright ring with "photon ring" signature from light orbiting black hole
- Asymmetric brightness distribution (brighter on one side)
- Structure consistent with prediction that shadow size ≈ 5 Schwarzschild radii for all spins
- No detected variability over observation period

**Consistency Checks**
- Results independent of imaging algorithm used
- Robust to reasonable variations in calibration
- Matches simulations of accreting gas around spinning black holes

---

## Key Equations and Formulas

**Schwarzschild Radius**
- r_s = 2GM/c²
- For M87: r_s ≈ 19.2 million km

**Shadow Diameter**
- d_shadow ≈ 5.2 r_s (approximately invariant with spin)

**Photon Sphere Radius**
- r_photon = 1.5 r_s (for non-spinning black hole)
- Higher order photon orbits visible in image (bound orbits near event horizon)

**Mass-Distance Relationship**
- Black hole mass constrained by observed angular size and known distance to M87
- Distance to M87: 16.8 ± 0.8 Mpc (from multiple independent measurements)

---

## Limitations and Caveats

**Observational Constraints**
- Single wavelength observation (230 GHz only)
- Limited uv-coverage due to geographic distribution of telescopes
- Image reconstruction inherently underdetermined (many algorithms possible)
- Weather and atmospheric conditions limit observation windows
- Modest variability limits integration time per baseline

**Physical Limitations**
- Cannot directly measure spin or determine black hole charge
- Accretion flow properties (density, temperature, magnetic field) degenerate with black hole parameters
- Image morphology depends on accretion physics, not just spacetime geometry
- Comparison to GRMHD models carries modeling assumptions

**Model Dependence**
- Derived parameters depend on assumed distance to M87
- Priors on imaging algorithms affect final image details
- Comparison to thin accretion disk models may not fully capture complex accretion flows

---

## Connections to Other Work

**General Relativity Tests**
- Provides first observational confirmation of black hole existence
- Tests no-hair theorem predictions (shadow size invariance with spin)
- Constrains theories of modified gravity that would predict different shadow geometries
- Validates Einstein's equations in strong-field regime

**Astrophysical Context**
- M87 is nearby active galactic nucleus with well-studied jet
- Black hole mass consistent with stellar dynamics measurements
- High spin possibly explained by previous galactic merger/accretion
- Related to other supermassive black holes in AGN and galactic nuclei

**Instrumentation Development**
- Pushes limits of VLBI at submillimeter wavelengths
- Demonstrates feasibility of future improvements (higher frequencies, more telescopes)
- Foundation for follow-up observations and monitoring

---

## Open Questions / Future Work

**Immediate Extensions**
- Multi-wavelength observations (lower frequencies, higher frequencies)
- Time-domain observations to measure variability
- Polarimetry to constrain magnetic field structure
- Monitoring for orbital precession or other dynamical signatures

**Improved Constraints**
- Addition of more telescopes to improve uv-coverage
- Space-based VLBI for higher resolution
- Independent mass measurements (stellar kinematics, dynamical modeling)
- Tests with other black holes (Sgr A*, other AGN)

**Physical Understanding**
- Detailed comparison to advanced accretion models (radiative transfer)
- Magnetic reconnection and particle acceleration near horizon
- Jet formation mechanism connection to black hole spin
- Evolution of accretion flow over longer timescales

---

## Relevance to RV/Transit Research

**Limited Direct Connection**
- This paper focuses on observational astrophysics of black holes via radio interferometry
- RV (radial velocity) and transit methods are exoplanet discovery techniques
- No direct application to exoplanet detection or characterization

**Potential Tangential Relevance**
- Data reduction and calibration techniques applicable to precision astronomy
- Statistical methods for parameter estimation from noisy observations
- Imaging reconstruction algorithms have broader applications
- Demonstrates importance of multi-telescope synergies (like transit timing arrays)

---

## Detailed Section Notes

**Introduction & Motivation**
- M87 chosen because: nearest supermassive black hole with sufficient angular size, strong radio source, well-studied
- Black holes theoretically predicted but never directly imaged
- Shadow size depends primarily on mass, makes excellent standard ruler for black hole identification
- Alternative explanations (exotic compact objects) ruled out by shadow properties

**Observations & Calibration (Pages 4-6)**
- EHT array includes: ALMA, APEX, IRAM 30m, James Clerk Maxwell Telescope, Large Millimeter Telescope, Submillimeter Array, Submillimeter Telescope, Atacama Pathfinder Experiment
- Correlated data combined to produce visibilities
- Baseline lengths 5,000-10,000 km critical for angular resolution
- Thermal noise dominated; systematic uncertainties smaller than statistical noise
- Closure phases used to verify calibration independent of telescope gains

**Imaging Methodology (Pages 6-8)**
- Four reconstruction algorithms applied blindly to prevent bias
- CLEAN algorithm: traditional approach, used in radio astronomy for decades
- Regularized Maximum Entropy: enforces smoothness
- Gaussian Process Imaging: Bayesian non-parametric approach
- DIFMAP: iterative hybrid approach
- All algorithms converge on similar image morphology

**Parameter Fitting (Pages 8-10)**
- Observed shadow diameter compared to theoretical predictions from Kerr metric
- GRMHD simulations of hot accretion flow (radiatively inefficient accretion)
- Grid of simulations spanning spin parameter a* from 0 to 1, viewing angle from 0 to 90°
- Goodness-of-fit metrics applied to find best-fitting models
- Systematic uncertainties from calibration, modeling propagated to final parameters

**Results Discussion (Pages 10-15)**
- Shadow asymmetry expected for inclined, spinning black holes
- Doppler beaming enhances one side of rotating accretion flow
- Comparison to simulations suggests high spin but cannot conclusively rule out lower spins
- Mass measurement precise because distance to M87 well-measured from Cepheid variables and tip of red giant branch
- No evidence for departure from general relativity
- Shadow size remarkably similar across simulations with different spins (consistency check)

**Conclusions & Implications**
- First direct image of black hole shadow
- Validates Einstein's general relativity in strong-field regime
- Opens new era of black hole astrophysics via imaging
- Future observations with more telescopes will refine measurements and explore accretion physics
- Demonstrates value of global collaboration in astrophysics

---

## Summary for Quick Reference

**What**: First image of a black hole shadow at M87's center using global radio telescope array
**How**: Event Horizon Telescope combining 8 radio telescopes at 230 GHz
**Result**: Bright asymmetric ring, 42 microarcseconds diameter, matches GR predictions
**Key number**: Black hole mass = 6.5 billion Suns
**Significance**: Direct confirmation of black holes and GR in strong-field limit
**Impact**: Opens observational black hole astronomy; foundation for future multi-wavelength, multi-telescope campaigns
