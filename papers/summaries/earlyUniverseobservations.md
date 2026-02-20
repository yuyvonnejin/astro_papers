# JWST Early Universe Observations and ACDM Cosmology

**Authors**: Rajendra P. Gupta (University of Ottawa)
**Year**: 2023
**Journal/Source**: arXiv (preprint)
**Pages**: 16
**PDF**: papers/earlyUniverseobservations.pdf

---

## What This Paper Does

This paper tests whether James Webb Space Telescope (JWST) observations of unusually large, massive galaxies at very high redshifts can be explained by alternative cosmological models. Standard ACDM (Lambda-CDM) predicts these galaxies should be much smaller at such early times. The author proposes hybrid models combining:
- **CCC+TL**: Conformal Cyclic Cosmology with Tired Light
- **ACDM+TL**: Lambda-CDM with Tired Light

These models stretch the cosmic timeline, allowing more time for massive galaxy formation and potentially resolving the "impossible early galaxy problem."

---

## Key Methods and Techniques

**Data Sources:**
- Pantheon+ supernova data (Scolnic et al. 2022, Brout et al. 2022)
- JWST high-redshift galaxy angular size measurements
- Previous NJWST observations from Lovyagin et al. 2022

**Models Tested:**
1. ACDM (standard Lambda-CDM)
2. CCC (Conformal Cyclic Cosmology, Penrose)
3. CCC+TL (CCC with Tired Light)
4. ACDM+TL (Lambda-CDM with Tired Light)
5. TL+ (modified Tired Light with flux correction)
6. TL (standard Tired Light)

**Fitting Approach:**
- Curve fitting using Matlab (χ² minimization)
- Analyzed distance modulus vs. redshift
- Calculated angular diameter distances
- Computed age vs. redshift relationships
- All hybrid models have 2 free parameters; chi-squared values ~745-746

**Key Equations Derived:**
- CCC scale factor evolution
- Hybrid models combining proper distances from two frameworks
- Analytic solutions for scale factor (Eq. 25)
- Proper distance formulas for each model

---

## Main Results

### Fitting Performance:
- ACDM and CCC: χ² ≈ 745.6 (good fit to Pantheon+ data)
- CCC+TL: χ² ≈ 745.3 (equally good fit)
- ACDM+TL: χ² ≈ 745.3 (equally good fit)
- TL+: χ² ≈ 749.9 (slightly worse)
- TL: χ² ≈ 2580 (poor fit - rejected)

All four main models pass the Pantheon+ supernova test equally well.

### Angular Diameter Distance:
- **CCC+TL shows unique behavior**: Exhibits a maximum around z ≈ 1-2 (characteristic of non-expanding models)
- **ACDM+TL**: Produces very large angular diameter distances at high z
- Standard ACDM and CCC: Monotonic increase with redshift
- CCC+TL predicts higher galaxy angular sizes at z > 10, better matching JWST observations

### Age of the Universe:
| Redshift | CCC+TL | ACDM+TL | ACDM | CCC |
|----------|---------|----------|------|-----|
| z = 5 | 5.8 Gyr | 1.7 Gyr | 0.6 Gyr | - |
| z = 10 | 3.5 Gyr | 0.7 Gyr | 0.4 Gyr | - |
| z = 20 | - | - | 0.3 Gyr | - |

**Critical finding**: CCC+TL provides 10-20× more cosmic time than ACDM at high redshifts (z = 10-20), enabling massive galaxy formation.

### Galaxy Size Predictions:
- ACDM predicts observed high-z galaxies should be 10% of expected sizes
- **CCC+TL resolves this**: Predicts sizes matching observations
- TL alone produces unrealistic size evolution and fails CMB tests
- CCC+TL remains consistent with isotropic CMB radiation

### Tired Light Contribution:
For hybrid models, tiring light provides:
- z ≈ 0: 22% of total redshift
- z ≈ 20: 10-18% of total redshift
- Multiplicative effect on redshift: (1+z) = (1+z_c)(1+z_t)

---

## Key Equations and Formulas

### CCC Model Scale Factor (Eq. 14):
```
ε = ε₀a⁻³exp(-a(t - t₀))
ε̇ = ε₀a⁻⁴f⁻², f = f(t₀), a = 1/(1+z)
```

### ACDM Hubble Parameter (Eq. 31):
```
d_p(t₀) = (c/H₀) ∫₀^z dz/√[Ω_m,0(1+z)³+1-Ω_m,0]
```

### CCC+TL Proper Distance (Eq. 30):
```
d_p(t₀) = c∫₀^z dz/[(H₀+α)(1+z)^(3/2)f^(-1/2)-α]
```

### Tired Light Distance (Eq. 34):
```
d_p = (c/H₀)ln(1 + z)
```

### Hybrid Model Distance (Eq. 35):
Integration combining CCC and TL components to determine expanding universe redshift z_c from observed z.

### Age Calculation (Eq. 50):
```
t = ∫₀^z dz/[−aα(t(z,α)+f^(-1/2)α^(-3/2)]
```

### Deceleration Parameter (Eq. 52):
```
q₀ = 1/2 + α/H₀ + (1/2)(α/H₀)² (CCC model)
```

### Distance Modulus (Eq. 28):
```
μ = 5log₁₀(d_p/1Mpc) + 5log₁₀(1+z) + 25
```

---

## Limitations and Caveats

**Data Uncertainties:**
- JWST galaxy size measurements at z > 10 still have large error bars
- Some reported high-redshift objects await spectroscopic confirmation
- Size evolution of galaxies at z > 10 not well measured
- Photometric redshifts may be inaccurate for bright sources

**Systematic Issues:**
- Paper does not include systematic uncertainties in Pantheon+ fitting (acknowledged by authors)
- Galaxy size evolution models uncertain (stellar mass profiles, mass-to-light ratios)
- Outskirts of galaxies often faint and hard to detect
- Selection effects in high-redshift samples not fully accounted for

**CMB Constraints:**
- TL models alone fail basic CMB isotropy tests
- Pure TL (χ² = 2580) clearly inadequate
- Tired light alone cannot explain universe observations
- Requires combination with expanding universe framework

**Model Limitations:**
- CCC+TL lacks clear physical mechanism for tiring light
- Coupling constants' variation (Dirac hypothesis) not fully justified
- CMB radiation isotropy not fully explained in CCC+TL framework
- Baryonic acoustic oscillations not addressed
- Big Bang nucleosynthesis predictions not discussed

**Unresolved Questions:**
- Why should light tire in a specific way?
- What is the physical source of the tiring mechanism?
- How do CCC+TL predictions compare to other early-universe observations?
- Can model explain other cosmological phenomena (BAO, BBN)?

---

## Connections to Other Work

### Related Theories:
- **Dirac's Varying Constants Hypothesis** (1937): Original proposal that G, c, and other constants vary with time
- **Conformal Cyclic Cosmology (Penrose)**: Framework underlying CCC model
- **Tired Light Concept (Zwicky)**: Photon energy loss with distance
- **ACDM/Lambda-CDM (standard model)**: Baseline comparison

### Prior Galaxy Observations:
- **Lovyagin et al. (2022)**: JWST angular size measurements triggering high-z size debate
- **Scolnic et al. (2022)**: Pantheon+ supernova compilation (fitting data)
- **Labbé et al. (2023)**: Early galaxy candidates at z ≈ 16-20
- **Adams et al. (2022)**: Early universe formation challenges

### Alternative Models Cited:
- Modified gravity theories (suggested by some authors)
- Dynamical dark energy models
- Extended ACDM variants
- Other varying-constant proposals

### Impact on Cosmological Debate:
Paper contributes to discussion of early galaxy formation problem that challenged ACDM during 2022-2023 JWST era.

---

## Open Questions / Future Work

**Observational Tests:**
1. Spectroscopic confirmation of highest-redshift JWST candidates
2. More precise measurements of galaxy angular diameters
3. Better understanding of galaxy size evolution mechanism
4. Independent age indicators for high-z galaxies (e.g., stellar population modeling)

**Theoretical Development:**
1. Physical justification for tired light mechanism in hybrid models
2. Explanation of why CMB remains isotropic in CCC+TL
3. Extension to baryon acoustic oscillations (BAO) data
4. Connection to big bang nucleosynthesis (BBN) predictions
5. Mach effect and local metric effects testing

**Model Comparisons:**
1. How do predictions compare on other high-z datasets?
2. Can models be distinguished at moderate redshifts (z ≈ 1-5)?
3. Testing against gravitational lensing observations
4. Consistency with X-ray background observations

**Fundamental Physics:**
1. Is varying constants picture viable beyond empirical fitting?
2. Can be model address Hubble tension?
3. Implications for dark matter/dark energy nature
4. Connection to quantum gravity frameworks?

---

## Relevance to RV/Transit Research

**Limited Direct Connection**, but relevant for context:

**Indirect Relevance:**
- **Distance determination**: All cosmological distance methods depend on model assumptions
- **Stellar age estimates**: If universe age differs (CCC+TL: 5.8 Gyr vs ACDM: 0.6 Gyr at z=5), stellar ages at different redshifts affected
- **Galaxy evolution timescales**: Affects expectations for planet host star ages in different populations
- **Redshift systematics**: Different models predict different photon energy losses, affecting spectroscopic analysis

**Why it Matters for Exoplanet Studies:**
- Host star ages determined from isochrones depend on cosmological age estimates
- Abundance patterns connected to galactic chemical evolution timescales
- Kinematic populations traced using proper motions, affected by distance scale calibration
- Planet formation timescales must be consistent with cosmic chronology

**Cautionary Note:**
Standard ACDM remains firmly established by multiple independent tests. This paper's alternative models remain speculative. Most exoplanet work uses ACDM assumptions.

---

## Detailed Section Notes

### Introduction & Background (Pages 1-2)
- JWST revealed unexpectedly mature galaxies at z > 10
- Standard predictions: these galaxies should be 10x smaller than observed
- Paper proposes extended cosmological models with more cosmic time
- Reviews varying constants hypothesis and CCC framework
- Motivates tired light as additional component

### Cosmological Models Section (Pages 2-6)

**CCC Model Development:**
- Friedmann equations with varying constants α and β
- Energy conservation with additional density evolution terms
- Scale factor dynamics lead to analytical solution (Eq. 25)
- Differs from ACDM primarily through coupling constants variation
- Can be viewed as ACDM with dynamic cosmological "constant"

**Tired Light Models:**
- Photon energy loss proportional to distance: hν ∝ energy
- Yields distance formula: d_p = (c/H₀)ln(1+z)
- Satisfies Hubble's law at low z (z << 1)
- Fails Pantheon+ data alone (χ² = 2580)
- Cannot explain CMB isotropy independently

**Hybrid Models (Pages 5-6):**
- CCC+TL: Combines expanding universe (CCC) with photon tiring
- ACDM+TL: Combines ACDM with photon tiring
- Key innovation: Uses two redshift components z_c (expansion) and z_t (tiring)
- Solves for z_c given observed z and model parameters
- Mathematical treatment involves cubic equations and iterative solutions

### Results Section (Pages 7-13)

**Pantheon+ Fitting:**
- All hybrid models fit supernova data equally well
- χ² values cluster around 745.3-745.6 for viable models
- TL+ model (with flux correction) χ² = 749.9
- Standard TL rejected decisively (χ² = 2580)

**Angular Diameter Distance (Figure 2):**
- CCC+TL shows turning point: increases to maximum then decreases at high z
- ACDM+TL maintains monotonic increase but with large values at high z
- Standard models (ACDM, CCC) monotonically increase
- Turning point in CCC+TL advantageous for explaining observed galaxy sizes

**Galaxy Size Problem (Figures 3, 7):**
- ACDM predicts 10 kpc objects at z ≈ 5-20 should appear ~1 kpc
- JWST observations show objects larger than ACDM predictions
- CCC+TL model curve matches observational data better
- Size multiplier (CCC+TL/ACDM) reaches 5.6× at z=5, 12.8× at z=15

**Age of Universe (Figures 4, 5):**
- Age ratio CCC+TL/ACDM ranges from 1.4× at z=0 to >10× at z=20
- CCC+TL age at z=10: 3.5 Gyr (vs ACDM 0.4 Gyr)
- Extended timeline allows massive galaxy assembly
- No conflict with observations up to z ≈ 20

**Tired Light Contribution (Figure 6):**
- Tiring accounts for 22% of redshift at z ≈ 0
- Decreases to ~10% at high redshifts (z > 100)
- Effect multiplicative: total (1+z) = (1+z_expanding)(1+z_tired)
- Relatively small contribution validates approximation procedures

### Discussion Section (Pages 12-13)

**Key Arguments:**
1. CCC+TL model provides necessary cosmic time for early massive galaxies
2. Model passes Pantheon+ test equally with standard models
3. Physical interpretation: varies fundamental constants (Dirac hypothesis)
4. Angular diameter distance behavior unique and testable

**Limitations Discussed:**
- Systematic uncertainties in data not fully propagated
- Galaxy size evolution uncertainties at z > 10
- Selection effects in JWST sample
- Spectroscopic confirmation still needed for highest-z objects

**Physical Basis:**
- CCC framework derived from Penrose's conformal cyclic cosmology
- Coupling constants variation follows Dirac's work
- Constraint: G/G = 3ε/c where ε = fractional constant change
- Comparison to other varying-constant proposals

**Alternative Perspectives:**
- Some authors propose modified gravity rather than new cosmology
- Others suggest ACDM simulations miss rapid galaxy formation channels
- Massive galaxy formation in early universe may require population III stars, AGN feedback
- Astrophysical solutions may not require new cosmology

### Conclusion (Page 14)

**Main Takeaway:**
- JWST's revolutionary role mirrors HST's impact on cosmology in 1990s
- Paper demonstrates hybrid models can accommodate deep-space observations
- CCC+TL provides self-consistent framework for early universe
- Resolves "impossible early galaxy problem" through timeline extension
- Eliminates need for new physics (stretches existing models instead)

**Future Relevance:**
- Model predictions testable with additional JWST observations
- Can help determine if early galaxy problem represents genuine cosmological crisis
- May contribute to understanding dark energy and universe expansion
- Connects to fundamental physics through varying constants

---

## Summary for Mobile Reading

**TL;DR:**
JWST found galaxies 10× larger than expected at high redshift. This paper tests hybrid cosmological models (CCC+TL and ACDM+TL) combining expanding universe frameworks with "tired light" (photon energy loss). These models fit supernova data as well as standard ACDM but predict 10-20× more cosmic time at z > 10, allowing massive galaxies to form. The CCC+TL model best matches JWST size observations, though the physical mechanism for photon tiring remains speculative.

**Key Fit Result:**
All models χ² ≈ 745 on Pantheon+ data. CCC+TL uniquely predicts galaxy sizes matching JWST observations.

**Critical Debate:**
Whether JWST observations indicate failed cosmology (supports CCC+TL, ACDM+TL) or missed astrophysics (galaxy formation faster than expected in standard ACDM). Paper shows first possibility viable but not conclusively proven.
