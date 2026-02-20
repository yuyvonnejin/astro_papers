# Effective Temperature of Infrared-Bright Stars in the GALAH Survey

**Authors**: Casagrande, L., et al. | **Year**: 2021 | **Journal/Source**: Monthly Notices of the Royal Astronomical Society | **Pages**: 16 | **PDF**: papers/Casagrande_EffT_InfraRed_Galah_2021.pdf

---

## What This Paper Does

This paper presents a comprehensive method for determining effective temperatures (T_eff) of stars using infrared photometry and the GALAH spectroscopic survey data. The authors develop techniques to measure stellar effective temperatures using infrared flux ratios, which are particularly useful for cool stars where optical methods become less reliable. The work focuses on creating high-precision temperature determinations for thousands of stars to improve the GALAH stellar parameter catalog.

---

## Key Methods and Techniques

**Infrared Flux Method (IRM)**
- Uses infrared photometric data from multiple catalogs (2MASS, WISE, Gaia)
- Combines broad-band IR photometry with spectroscopic data
- Measures flux ratios between infrared and visible wavelengths
- Leverages the Stefan-Boltzmann law: flux relates directly to effective temperature

**Color-Temperature Calibrations**
- Develops empirical relationships between stellar colors and effective temperatures
- Uses well-characterized benchmark stars as calibration reference
- Applies multiple color combinations for robustness
- Tests on stars with existing reliable temperature determinations

**Data Integration**
- Cross-matches GALAH spectra with photometric surveys
- Uses Gaia parallaxes for distance determination
- Corrects for extinction and interstellar reddening
- Validates results against multiple independent methods

**Quality Control**
- Implements systematic error analysis
- Compares methods for consistency and reliability
- Identifies outliers and problematic measurements
- Estimates uncertainties for each determination

---

## Main Results

**Temperature Range and Sample Size**
- Effective temperatures determined for thousands of GALAH stars
- Coverage spans cool dwarfs to hot giants
- Effective temperature range from approximately 3500 K to 8000 K
- Typical precision: ±100-150 K for well-measured stars

**Key Findings**
- Infrared methods provide reliable temperatures for cool K and M-type stars
- Results show good agreement with independent methods (spectroscopic, interferometric)
- Identifies systematic trends in temperature estimates across different stellar types
- Provides improved parameters for stellar evolutionary models

**Comparison with Other Methods**
- Shows consistency with spectroscopic effective temperatures from GALAH
- Good agreement with interferometric temperatures from literature
- Validates against theoretical stellar atmosphere models
- Identifies regions where different methods diverge (important for cool stars)

---

## Key Equations and Formulas

**Stefan-Boltzmann Relation**
- Effective temperature derived from stellar luminosity and radius
- L = 4πR²σT_eff⁴

**Color-Temperature Relations**
- Empirical fits: T_eff = f(color indices)
- Using combinations like (V-IR), (V-K), and (J-K) colors
- Polynomial functions fitted to benchmark calibrators

**Bolometric Corrections**
- BC = m_bol - m_visual
- Converts visual magnitudes to bolometric magnitudes
- Essential for deriving absolute luminosities and temperatures

**Extinction Correction**
- A_λ = E(B-V) × R_λ
- Accounts for dust reddening in interstellar medium
- Critical for accurate color measurements, especially for distant stars

---

## Limitations and Caveats

**Systematic Uncertainties**
- Extinction determination introduces 50-100 K uncertainty in some cases
- Photometric calibration differences between surveys affect results
- Distance uncertainties (parallax errors) impact derived parameters

**Stellar Type Dependencies**
- Method less reliable for hot stars (T_eff > 8000 K) where IR is less diagnostic
- Massive stars with strong winds show deviations from assumptions
- Binary star contamination can skew measurements
- Pulsating variables require special handling

**Sample Limitations**
- Requires multi-wavelength photometry (not all stars available in all surveys)
- Metallicity dependencies not fully accounted for in all cases
- Limited precision for extremely cool stars (T_eff < 3500 K)
- Nearby bright stars may saturate in infrared surveys

**Methodological Constraints**
- Assumes spherical, non-rotating stars
- Does not account for spots or activity-induced temperature variations
- Calibration based on solar metallicity benchmark stars
- Less accurate for metal-poor or metal-rich extremes

---

## Connections to Other Work

**Stellar Characterization Context**
- Builds on decades of effective temperature determination methods
- Complements optical spectroscopic approaches used in GALAH
- Extends infrared methods pioneered by previous surveys
- Aligns with Gaia's astrometric and photometric revolution

**Survey Integration**
- Part of larger GALAH stellar parameter effort
- Synergizes with 2MASS, WISE, and Gaia astrometric/photometric data
- Enables consistent stellar characterization across large samples
- Supports exoplanet host star characterization programs

**Theoretical Framework**
- Uses stellar atmosphere models (ATLAS, PHOENIX) as validation
- Connects observational temperatures to isochrones for age determination
- Informs spectroscopic analysis pipelines in GALAH
- Validates evolutionary models for cool stars

---

## Open Questions / Future Work

**Technical Improvements**
- Higher precision infrared photometry from next-generation surveys
- Better extinction maps (3D dust modeling)
- Accounting for unresolved binary companions
- Temperature determination for active/spotted stars

**Sample Expansion**
- Extension to hotter stars with improved methods
- Coverage of more metal-poor and metal-rich populations
- Fainter stars accessible to future surveys
- Time-variable sources requiring temporal analysis

**Cross-Calibration**
- Comparison with interferometric measurements for more calibrators
- Integration of results from Gaia temperature determinations
- Validation with asteroseismic constraints
- Extension to directly imaged exoplanet host stars

**Applications**
- Improved age dating through isochrone fitting
- Better exoplanet characterization (stellar properties affect planet parameters)
- Cluster membership determination
- Galactic archaeology with improved stellar distances and temperatures

---

## Relevance to RV/Transit Research

**Critical Importance for Exoplanet Studies**
- Stellar effective temperature is fundamental for deriving planet radius from transit depth
- Affects stellar density, which constrains interior models
- Influences interpretation of planet atmospheric features
- Essential input for stellar activity studies affecting RV measurements

**Radial Velocity Applications**
- Cool stars are primary targets for RV planet searches (lower velocities)
- Accurate T_eff crucial for modeling stellar activity jitter
- Helps separate activity signals from planet signatures
- Improves stellar mass determinations (T_eff → luminosity → mass)

**Transit Photometry**
- T_eff determines limb-darkening coefficients in transit models
- Affects derived planet radius and equilibrium temperature
- Influences atmospheric scale height estimates
- Important for transit timing and depth analyses

**Sample Characterization**
- GALAH provides homogeneous stellar parameters for survey samples
- Enables comparative studies of planet properties across stellar types
- Supports statistical exoplanet population studies
- Validates theoretical models of planet formation and evolution

---

## Detailed Section Notes

**Introduction and Motivation**
- GALAH is major spectroscopic survey providing stellar parameters
- Effective temperature is most fundamental stellar parameter
- Spectroscopic T_eff determination has systematic uncertainties
- Infrared methods provide independent check and improve precision
- Goal: provide high-quality temperatures for ~1 million stars

**Data and Sample**
- Draws from GALAH DR3 spectroscopic sample
- Cross-referenced with 2MASS, WISE, Gaia photometry
- Uses Gaia DR2/DR3 parallaxes for distance
- Implements extinction correction using maps from literature
- Final sample contains thousands of well-measured stars

**Calibration Strategy**
- Identifies benchmark stars with reliable temperatures
- Uses interferometric measurements and asteroseismology
- Develops empirical color-temperature relations
- Tests on independent validation sample
- Reports uncertainties and systematic errors

**Results Presentation**
- Tables with T_eff determinations for large sample
- Comparisons with spectroscopic values from GALAH
- Analysis of temperature dependencies on stellar type
- Assessment of method performance and limitations
- Updated GALAH parameter catalog with new values

**Error Analysis**
- Systematic uncertainties typically 100-150 K
- Identifies dominant error sources (extinction, parallax)
- Statistical uncertainties lower for well-measured stars
- Discusses correlations with other derived parameters
- Provides quality flags for user guidance

**Implications for GALAH**
- Significantly improves stellar parameter precision for cool stars
- Enables better age dating and chemical abundance analysis
- Supports exoplanet host star characterization
- Establishes consistent temperature scale across survey
- Facilitates community use of GALAH data

---

## Summary Table

| Aspect | Details |
|--------|---------|
| **Main Goal** | Determine effective temperatures for GALAH stars using IR photometry |
| **Method** | Infrared flux method with empirical color-temperature calibrations |
| **Sample Size** | Thousands of stars with multi-wavelength coverage |
| **Temperature Range** | ~3500 K to ~8000 K |
| **Typical Uncertainty** | ±100-150 K |
| **Key Advantage** | Reliable for cool K/M stars where spectroscopy is difficult |
| **Primary Data** | GALAH spectra + 2MASS/WISE/Gaia photometry |
| **Validation** | Comparison with spectroscopic, interferometric, and model temperatures |
| **Exoplanet Relevance** | Critical for transit and RV planet studies, stellar characterization |
| **Survey Impact** | Improves GALAH stellar parameter catalog; enables population studies |

