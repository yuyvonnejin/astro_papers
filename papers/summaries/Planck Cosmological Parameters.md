# Planck 2018 Results. VI. Cosmological Parameters

**Authors**: Planck Collaboration
**Year**: 2018
**Journal/Source**: Astronomy & Astrophysics, Vol. 641, A6
**Pages**: 73 pages
**PDF**: papers/Planck Cosmological Parameters.pdf

---

## What This Paper Does

This landmark paper presents the final cosmological parameter constraints from the Planck mission's 2018 data release. Using the full suite of temperature, polarization, and lensing data from Planck's high-frequency (HFI) and low-frequency (LFI) instruments, the collaboration determines the fundamental parameters of the Lambda-CDM (ΛCDM) model with unprecedented precision. The paper also explores constraints on extended models beyond the standard ΛCDM framework, including neutrino physics, curvature, and dark energy variations.

---

## Key Methods and Techniques

**Primary Datasets:**
- Planck 2018 CMB temperature power spectrum (2.6 arcmin resolution)
- Planck low-multipole data from commander algorithm
- Planck E-mode and lensing potential power spectra
- High-ℓ polarization from SMICA, NILC, and SEVEM methods

**Analysis Approaches:**
- CamSpec likelihood code with cleaned IT+lowE methodology
- Full-mission, temperature-only, and low-multipole variants
- Joint analysis with external datasets: BAO measurements, H₀ measurements, and other surveys
- Bayesian parameter estimation with importance sampling

**Foreground Modeling:**
- Multi-component thermal dust and synchrotron separation
- CIB (Cosmic Infrared Background) parametrization
- Free-free, spinning dust, and point-source modeling
- Frequency-dependent cleaning and bandpass considerations

**Systematic Treatments:**
- Detailed beam-leakage and residual foreground analysis
- Instrumental effects and calibration uncertainties
- Cross-frequency consistency checks (TT, TE, EE, ℓℓ combinations)
- Monte Carlo simulations for foreground validation

---

## Main Results

**Base ΛCDM Model Parameters:**

| Parameter | Value | Uncertainty |
|-----------|-------|------------|
| Ω_bh² | 0.02237 | ±0.00015 |
| Ω_ch² | 0.1201 | ±0.0027 |
| 100θ_MC | 1.04092 | ±0.00031 |
| τ | 0.0544 | ±0.0081 |
| ln(10¹⁰A_s) | 3.040 | ±0.018 |
| n_s | 0.9649 | ±0.0042 |

**Derived Parameters:**
- Age of universe: 13.801 ± 0.024 Gyr
- H₀ (from Planck alone): 67.4 ± 0.5 km/s/Mpc
- Ω_m: 0.315 ± 0.007 (total matter density)
- σ₈: 0.811 ± 0.006 (matter perturbation amplitude)
- Ω_Λ: 0.685 ± 0.007 (dark energy density)

**Consistency Checks:**
- Tension with local H₀ measurements persists at 4-5σ (Planck vs. SH0ES)
- Baryon acoustic oscillation joint analysis preferred for tension reconciliation
- Low-ℓ CMB data shows consistency with high-ℓ constraints

**Extended Models:**
- Neutrino mass: Σmν < 0.12 eV (95% CL)
- Running of spectral index: dn_s/d ln k = −0.0043 ± 0.0063
- Spatial curvature: |Ω_K| < 0.0037 (95% CL)
- Dark energy equation of state: w = −1.028 ± 0.032 (consistent with Λ)

---

## Key Equations and Formulas

**Power Spectrum Likelihood (CamSpec):**
The cleaned, uncleaned CamSpec spectra are compared via:

$$C_{\ell}^{TT,\text{clean}} = (1+a^{\text{ff}})(1+a^{\text{cc2}}C_{\ell}^{TT,\text{cc}} - (1+a^{\text{ff}})a^{\text{cc}}C_{\ell}^{\text{ff,cc}}$$

**Foreground Modeling:**
Residual foregrounds modeled through multi-component fits with frequency-dependent amplitudes and spectral indices.

**Beam-Deconvolved Spectra:**
Full accounting of beam effects in multipole-dependent power spectrum extraction using circular Gaussian approximations with higher-order corrections.

**Distance Measurements:**
- Comoving distance: dₘ(z) = (c/H₀) ∫₀^z dz'/E(z')
- Angular diameter distance: d_A = dₘ/(1+z)
- Luminosity distance: d_L = (1+z)²d_A

---

## Limitations and Caveats

**Systematic Uncertainties:**
- Residual foreground contamination dominates high-ℓ uncertainties
- Beam convolution introduces correlations in temperature-polarization cross-terms
- Polarization data quality degrades at lowest multipoles (ℓ < 5)

**Model Assumptions:**
- Assumes exact ΛCDM framework for base model results
- Flat spatial geometry assumed in most analyses
- Primordial gravitational waves (tensor modes) highly constrained but not detected

**Data Tensions:**
- H₀ tension with local measurements (Cepheid variables, SH0ES) remains unresolved
- Lensing amplitude (A_L) shows 2-3σ preference for higher values in some analysis chains
- S₈ tension with weak-lensing surveys partially mitigated with lensing data inclusion

**Coverage and Resolution:**
- Frequency coverage limited by atmospheric opacity and foreground complexity
- Angular resolution set by 5' FWHM beam at highest frequencies
- Low-ℓ data (ℓ < 30) limited by sample variance cosmic variance

---

## Connections to Other Work

**Complementary Observations:**
- Joint analysis with Baryon Acoustic Oscillation (BAO) surveys (SDSS, 2dFGRS)
- Cross-checks with Type Ia supernovae luminosity distance measurements
- Integration with weak gravitational lensing data
- Consistency with Big Bang Nucleosynthesis predictions

**Methodology Legacy:**
- Extends techniques from Planck 2015 release with improved foreground modeling
- Builds on Planck Low Frequency Instrument data legacy
- Incorporates advances from intermediate Planck releases (intermediate results, legacy papers)

**Theoretical Context:**
- Validates inflation paradigm: consistency with Harrison-Zeldovich-like spectrum (n_s ≈ 0.96)
- Tests scalar-tensor theories through spectral index constraints
- Informs dark matter and dark energy phenomenology

---

## Open Questions / Future Work

**Persistent Tensions:**
- Local H₀ measurements conflict with Planck predictions; requires new physics or systematics resolution
- Lensing amplitude anomalies suggest possible early dark energy or modified gravity
- S₈ (matter clumping) discrepancies with weak-lensing surveys remain unresolved

**Future Improvements:**
- Next-generation CMB missions (Simons Observatory, CMB-S4) will improve angular resolution and sensitivity
- Joint analysis frameworks with multiple independent datasets needed to break parameter degeneracies
- Alternative foreground modeling approaches may reduce systematic uncertainties

**Physics Beyond ΛCDM:**
- Sterile neutrino constraints remain weak; improved via future oscillation data
- Primordial magnetic fields still largely unconstrained by CMB
- Early universe physics (curvaton models, axions) requires complementary probes

---

## Relevance to RV/Transit Research

**Limited Direct Connection:**
This cosmological parameters paper focuses on universe-scale properties (expansion history, composition) rather than exoplanet detection methods (radial velocity, transit photometry). However, some minor relevance exists:

**Indirect Connections:**
- **Age constraints**: Planck-derived age (13.8 Gyr) anchors stellar age estimates, affecting RV noise characterization
- **Halo models**: Dark matter distribution understanding informs stellar kinematics in Milky Way (relevant for RV target selection)
- **Stellar metallicity**: Abundance patterns linked to cosmological nucleosynthesis theory constrained by Planck
- **Background galaxies**: RV/transit surveys often avoid high-extinction regions correlated with cosmic structures mapped via Planck

**Not Relevant For:**
- Exoplanet mass/radius determination
- RV measurement techniques or precision
- Transit timing variations
- Host star characterization methods

---

## Detailed Section Notes

**Introduction & Motivation (Sections 1-2):**
Paper frames ΛCDM constraints as critical for understanding universe composition, expansion, and age. Planck's unique sensitivity to early-universe physics (recombination era) complements late-universe distance measurements. Highlights improved polarization data quality versus 2015 release.

**Data and Methods (Sections 3-5):**
Describes HFI/LFI instrument characteristics, data selection criteria (removing Galactic plane, masking point sources), and likelihood construction. CamSpec code uses frequentist approach with Bayesian parameter estimation. Temperature data extends to ℓ=2508, polarization to ℓ=1996.

**Foreground Treatment (Section 6):**
Thermal dust dominates high frequencies; separable via spectral index. Synchrotron, free-free, spinning dust, and CIB each parametrized independently. Point-source masking and Poisson power subtraction crucial for ℓ > 1500. Validation via simulations and cross-frequency checks.

**Results—Base Model (Section 7):**
Six-parameter ΛCDM fits yield H₀ = 67.4 km/s/Mpc. Consistency across temperature-only, temperature+low-ℓ polarization, and joint polarization analyses demonstrates robustness. Table 1 (main results table) provides standard deviations and 95% confidence intervals.

**Results—Extended Models (Section 8):**
Explores neutrino masses (Σmν limit), curvature, running of spectral index, and dynamical dark energy. None significantly improve fit; all consistent with ΛCDM. Degeneracies between parameters limit constraining power for extensions.

**Joint Analyses (Section 9):**
Combining Planck with BAO data (SDSS MGS, BOSS, eBOSS) and H₀ measurements explores H₀ tension. Demonstrates tension cannot be resolved within ΛCDM without invoking systematic errors or new physics (e.g., early dark energy).

**Consistency Tests (Section 10):**
Tests lensing consistency, beam effects, multipole binning choices. Demonstrates stability of constraints and validates systematic error budgets. Appendix A provides detailed CamSpec likelihood derivation and parameter equivalences with P15k.

---

## Summary Statistics

- **Total pages analyzed**: 73
- **Figure count**: ~15 major figures (parameter constraint plots, residuals, corner plots)
- **Table count**: ~8 major results tables (base model, extensions, joint analyses)
- **Citations**: 400+ references spanning cosmology, CMB physics, and instrumentation
- **Key innovation**: Cleaned IT+lowE likelihood improving foreground robustness over 2015 release
- **Timeline**: Data release 2018; final results represent 4+ years of detailed systematic validation

