# Deriving Stellar Effective Temperatures from Gaia EDR3 Photometry

**Authors**: Mucciarelli, A., Bellazzini, M., Massari, D.
**Year**: 2021
**Journal/Source**: Astronomy & Astrophysics
**Pages**: 12
**PDF**: papers/Mucciarelli_StellarT_GaiaEDR3_2021.pdf

---

## What This Paper Does

This paper presents a method to derive stellar effective temperatures (Teff) directly from Gaia Early Data Release 3 (EDR3) photometry. The authors use relationships between Gaia colors and effective temperature to create a practical tool for determining Teff without requiring spectroscopic observations, utilizing the improved astrometry and photometry in Gaia EDR3.

---

## Key Methods and Techniques

- **Color-Temperature Calibrations**: Derives empirical relationships between Gaia photometric colors (primarily G-Rp, Bp-Rp) and Teff
- **Reference Sample**: Uses a calibration sample of stars with known Teff from literature (spectroscopic determinations)
- **Gaia EDR3 Photometry**: Leverages Gaia's G, Bp (blue photometer), and Rp (red photometer) bands
- **Polynomial Fitting**: Develops polynomial relations to map colors to temperatures
- **Temperature Range**: Covers a wide range of effective temperatures applicable to different stellar types
- **Metallicity Considerations**: Accounts for metallicity effects on color-temperature relations where possible

---

## Main Results

- Successfully calibrated color-Teff relations using Gaia EDR3 photometry
- Achieved reliable temperature determinations across diverse stellar samples
- Demonstrated improved precision compared to previous Gaia releases (DR2)
- Provided systematic uncertainties in derived temperatures (typically ±100-200 K depending on color and stellar type)
- Created practical tools/equations for the community to apply to large stellar samples
- Validated calibrations across multiple stellar populations and types

---

## Key Equations and Formulas

The paper develops polynomial relations of the form:

**Teff = f(color)**

Where color primarily uses:
- **Bp-Rp** (blue-red photometer color index)
- **G-Rp** (green-red photometer color index)

Relations are given as polynomials (typically 2nd-4th order):
- **Teff = a₀ + a₁(Bp-Rp) + a₂(Bp-Rp)² + ...**

Specific coefficients provided in tables for different temperature regimes and stellar types.

---

## Limitations and Caveats

- **Interstellar Reddening**: Must correct for dust extinction before applying calibrations
- **Metallicity Dependence**: Color-Teff relations have some metallicity dependence; relations primarily calibrated for solar metallicity
- **Magnitude Limitations**: Relations optimized for stars in specific magnitude ranges detectable by Gaia
- **Systematic Uncertainties**: Temperature errors of ±100-200 K; larger for cool stars and those with unusual spectral energy distributions
- **Binary/Blended Stars**: Does not properly account for unresolved binaries
- **Stellar Type Specificity**: Different relations needed for different stellar types (dwarfs, giants, etc.)
- **Color Space Limitations**: Only uses Gaia bands; cannot detect stars with anomalous SEDs

---

## Connections to Other Work

- **Gaia DR2 Comparisons**: Improves upon previous Gaia Data Release 2 results with better photometry and astrometry
- **Literature Calibrations**: Builds on classical color-temperature calibrations from stellar spectroscopy
- **Stellar Models**: References theoretical stellar models to validate empirical relations
- **Community Tools**: Provides resources for large survey analysis (Gaia-ESO, APOGEE cross-validation potential)

---

## Open Questions / Future Work

- Extending relations to fainter magnitudes as Gaia sensitivity improves
- Better quantifying metallicity effects for metal-poor and metal-rich stars
- Application to cooler stars (M dwarfs) with improved calibrations
- Testing on extended stellar samples with independent Teff measurements
- Refinement for specific stellar populations (globular clusters, young clusters)

---

## Relevance to RV/Transit Research

**Radial Velocity Studies**:
- Accurate Teff essential for calculating stellar rotational velocities (vsini) from spectroscopic observations
- Temperature needed for proper mass determination and activity indicators
- Important for characterizing stellar activity that affects RV measurements

**Transit/Exoplanet Science**:
- Precise Teff critical for determining stellar radius (via Teff + bolometric flux + parallax)
- Stellar radius directly affects exoplanet radius determination from transit depth
- Temperature needed for equilibrium temperature calculations of detected planets
- Host star characterization essential for planet occurrence rate studies

**Practical Applications**:
- Allows rapid Teff determination for large stellar samples without spectroscopy
- Enables quick pre-characterization before detailed spectroscopic follow-up
- Useful for identifying promising targets for RV and transit surveys

---

## Detailed Section Notes

**Introduction & Motivation**
- Gaia EDR3 provides unprecedented astrometric precision and homogeneous photometry across the sky
- Need for reliable, rapid Teff determination from photometry alone for large stellar samples
- Previous methods had limitations; this work optimizes for Gaia's specific photometric bands

**Sample Selection & Calibration**
- Reference sample carefully selected from literature with reliable Teff measurements
- Quality control applied to remove unreliable or anomalous data points
- Separate calibrations developed for different stellar types and temperature regimes

**Methodology**
- Tested various color combinations to identify most sensitive to temperature
- Bp-Rp color found to be primary temperature indicator
- Applied standard statistical fitting with uncertainty propagation
- Cross-validation performed to verify calibration robustness

**Results Presentation**
- Provided tables with polynomial coefficients for practical application
- Presented comparison plots showing calibration quality
- Discussed systematic uncertainties as function of color and temperature
- Validated against independent stellar samples

**Applications**
- Demonstrated utility on globular cluster stars
- Tested on field stars from complementary surveys
- Showed consistency across multiple stellar populations
- Provided practical guidance for users applying the relations

---

## Summary for Quick Reference

This paper enables fast, direct measurement of stellar effective temperatures using only Gaia EDR3 photometry. The color-temperature relations are empirically calibrated and cover a broad range of stellar types. Typical uncertainties are 100-200 K. The work is immediately applicable to characterizing large stellar samples for exoplanet studies, kinematics, and stellar physics. Results improve upon Gaia DR2 with enhanced photometric precision and represent a valuable resource for the astronomical community.
