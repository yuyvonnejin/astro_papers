# A Comprehensive Measurement of H₀ from SHOES

**Authors**: Adam G. Riess et al. **Year**: 2022 **Journal/Source**: ApJ **Pages**: 67 pages **PDF**: papers/Riess_LocalValHubbleConstant_2022.pdf

---

## What This Paper Does

Presents a definitive local measurement of the Hubble constant (H₀) using the SH0ES (Supernova H₀ for the Equation of State) collaboration. Combines Cepheid variable distance measurements with Type Ia supernovae (SNe Ia) calibrations to determine H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹. This value exceeds Planck+ACDM predictions by 5σ (one in 3.5 million chance), making it impossible to reconcile by random chance alone.

---

## Key Methods and Techniques

**Distance Ladder Approach:**
- First rung: Cepheid variables measured in nearby galaxies via period-luminosity (P-L) relation
- Second/third rungs: Type Ia supernovae calibrated using Cepheid distances
- Final rung: Hubble flow galaxies with SNe Ia for cosmological distances

**Cepheid Measurements:**
- Period-luminosity relation: Longer period → intrinsically brighter
- Photometry: HST imaging with aperture correction and background subtraction
- Metallicity effects: Calibrated using multiple diagnostic systems (PP04, EDD)
- Sample: 37 Cepheid-hosting galaxies, 42 SNe Ia total

**Supernova Analysis:**
- 46 SNe Ia with good photometric data
- Standardization methods: Light-curve fitting (MLCS2k2), template fitting
- Two independent analyses: EDD (Milne et al.) and CCIP/F21 methods
- Key equations for magnitude correction via dust extinction and color

**Photometric Techniques:**
- Scene modeling/crowded-field photometry for aperture measurements
- Wesenheit magnitude system: Magnitude-color combination reducing extinction uncertainty
- Systematic uncertainty from background determination: ±0.006 mag

---

## Main Results

**Primary H₀ Determination:**
- Cepheid-only calibration (42 SNe Ia): H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹ (systematics)
- Combined Cepheid + TRGB: H₀ = 72.53 ± 0.99 km s⁻¹ Mpc⁻¹
- Exceeds Planck+ACDM (67.4 km s⁻¹ Mpc⁻¹) by 5σ

**Consistency Tests:**
- TRGB and Cepheid measurements agree when using same anchors (difference: 0.04 mag)
- Dispersions: σ = 0.130 mag for SNe Ia vs Cepheid distances (consistent with expected noise)
- Three geometric anchors (LMC, MW, M31) all consistent with each other

**Secondary Results:**
- SNe Ia standardization consistent across independent analyses
- No significant distance trends with wavelength or extinction
- Host galaxy properties (SFR, mass) well-matched between calibrator and Hubble-flow samples
- Mean of 67 analysis variants: 73.25 km s⁻¹ Mpc⁻¹ (0.3 km s⁻¹ Mpc⁻¹ higher than baseline)

---

## Key Equations and Formulas

**Period-Luminosity Relation:**
- M = a + b·log(P) where M is absolute magnitude, P is period in days
- Metallicity correction: ΔM proportional to [O/H]
- Distance modulus: μ = m - M = 5 log(d) - 5

**Wesenheit Magnitude (Dust-Independent):**
- W = m_V - R(m_V - m_I) where R ≈ 1.0-1.5 for reddening ratio
- Reduces extinction uncertainty by combining optical bands

**SNe Ia Standardization:**
- Apparent magnitude corrected for light-curve shape and color
- Intrinsic dispersion: σ ≈ 0.15 mag (Hubble-flow sample)
- Systematic uncertainty sources itemized in Table 8

**Hubble Constant:**
- H₀ = c·z/d where z is redshift, d is distance
- Angular diameter distance (LSST) and other methods provide complementary constraints

---

## Limitations and Caveats

**Methodological Uncertainties:**
- Background determination: ±0.006 mag systematic
- Crowding in dense regions affects Cepheid photometry accuracy
- Metallicity scale dependent on stellar atmosphere models (±0.15 dex uncertainty)
- Reddening ratio R poorly constrained for some hosts, limited by Cepheid color range

**Sample Limitations:**
- Small sample size (37 Cepheid hosts) can introduce statistical fluctuations
- Bias possible if calibrator sample differs from Hubble-flow sample in uncontrolled ways
- SNe Ia selection effects may introduce subtle biases despite quality cuts

**Known Systematic Issues:**
- Tip of the RGB (TRGB) location in NGC 4258: ±0.025 mag difference from EDD/CCIP
- Survey differences (CSP, foundation): Some SNe from single surveys can bias results
- Zeropoint uncertainties across different telescopes and photometric systems
- Extinction-related uncertainties in color-magnitude corrections

**Hubble Tension Context:**
- Result cannot be reconciled with Planck+ACDM by chance (5σ discrepancy)
- Could indicate: early-universe systematics, new physics, local void structures, or unknown systematic effects
- Multiple proposed resolutions remain speculative without clear observational support

---

## Connections to Other Work

**Distance Ladder Methods:**
- Builds on decades of Cepheid variable research (starting with Leavitt 1912)
- Incorporates improvements from previous SHOES collaborations and R16/R19 analyses
- Compares with TRGB anchor methods used in parallel studies

**Supernova Standardization:**
- Uses Phillips et al. (1993) light-curve-shape relation for SNe Ia standardization
- Incorporates recent refinements in standardization techniques (EDD, CCIP methods)
- Related to work by Scolnic et al. on SN photometry and calibration

**Metallicity Calibrations:**
- References PP04 and earlier diagnostics (Z94, Asplund et al. 2005 solar abundance scale)
- Discusses potential biases from using Milky Way metallicity relations on extragalactic sources

**Hubble Tension Literature:**
- Acknowledges proposals: scalar-field dark energy, early recombination, neutrino interactions, metric modifications
- Notes that most proposed solutions require specificity to be viable
- Emphasizes need for independent H(z) measurements and improved early-universe constraints

---

## Open Questions / Future Work

**Immediate Opportunities:**
- Improved characterization of H(z) with new facilities (CMB Stage 4, JWST, Simons Observatory)
- New neutrino experiments to test particle physics explanations
- Higher-resolution infrared observations to refine local measurements

**Systematic Improvements Needed:**
- Better constraints on Cepheid metallicity effects with modern stellar models
- Refined dust extinction mapping and standardized reddening laws
- Independent geometric anchors (parallax improvements from Gaia)
- Expanded SNe Ia samples to reduce statistical fluctuations

**Theoretical Questions:**
- How to test whether tension reflects early-universe physics, late-universe properties, or systematics
- Role of local structures (void, under/overdensities) in biasing local measurements
- Whether improvements in H(z) measurements can isolate the discrepancy's origin

**Proposed Tests:**
- Angular diameter distances from gravitational lensing systems
- Megamaser distances in additional galaxies
- Cross-checks with independent cosmological probes (BAO, Supernovae at intermediate z)

---

## Relevance to RV/Transit Research

**Limited Direct Connection** but important context:

- Similar systematic photometry techniques (aperture correction, background determination) apply to exoplanet transit observations
- Period-luminosity relations in Cepheids are conceptually related to transit timing variations and orbital dynamics
- Understanding stellar properties (metallicity, surface gravity) relevant for both stellar distances and exoplanet characterization
- Photometric accuracy requirements (~0.1% for SNe Ia) exceed typical exoplanet transit requirements but use related methodology

**Indirect Relevance:**
- Hubble constant determines cosmic distance scale, affecting interpretation of transiting exoplanet host star distances
- Improved distance measurements improve stellar radius and composition determinations for exoplanet hosts
- Systematic treatment of photometric uncertainties provides methodology potentially applicable to high-precision transit studies

---

## Detailed Section Notes

**Section 1-2: Introduction & Motivation**
- Hubble tension is central science driver
- Previous measurements (R16, R19) form foundation; this work consolidates and extends
- Goal is reproducible, detailed accounting of all systematic effects

**Section 3: The Distance Ladder**
- Detailed descriptions of Cepheid selection, photometry procedures, and data reduction
- Independent tests of photometric accuracy via comparison with PSF-based methods
- Aperture photometry advantages: simpler physics, easier to debug and reproduce

**Section 4: Cepheid Distances & Metallicity**
- Extensive discussion of metallicity calibration using multiple diagnostic systems
- Comparison between MW Cepheids and extragalactic samples reveals consistency
- Oxygen abundance gradient properly accounted for

**Section 5: SN Ia Calibration & Standardization**
- Detailed analysis of systematics in each SN measurement
- Independent verification from EDD and CCIP analyses showing ~0.04 mag agreement
- Discussion of SN host galaxy properties ruling out strong selection effects

**Section 6: Cepheid-TRGB Consistency**
- Direct comparison using NGC 4258 as reference with both Cepheid and TRGB distances
- Consistency at 1σ level despite different methods and systematic uncertainties
- TRGB provides independent confirmation of distance scale

**Section 7: Systematic Uncertainties**
- Exhaustive Table 8 listing all sources of H₀ variation (TRGB/Cepheid, SN sample, anchors, flows)
- Each term clearly attributed and quantified
- Cumulative assessment yields systematic uncertainty floor

**Section 8: The Hubble Tension**
- Discussion of proposed resolutions with honest assessment of viability
- Emphasis on need for independent, speculative proposals to be tested with rigor
- Recommendation for new facilities and measurements to break degeneracies

**Appendices A-D: Technical Details**
- Spectroscopic classification of SNe Ia calibrators (Deep SIP analysis)
- Photometric properties distributions (color, light curve shape, host mass)
- Detailed Cepheid photometry methodology with independent validation
- Technical discussion of Wesenheit magnitude system and reddening uncertainties

---

## Summary Table: Key Numbers

| Quantity | Value | Uncertainty |
|----------|-------|-------------|
| H₀ (Cepheid-only) | 73.04 | ±1.04 km s⁻¹ Mpc⁻¹ |
| H₀ (Cepheid+TRGB) | 72.53 | ±0.99 km s⁻¹ Mpc⁻¹ |
| Planck+ACDM | 67.4 | km s⁻¹ Mpc⁻¹ |
| Tension | 5σ | (1 in 3.5 million) |
| Cepheid hosts | 37 | galaxies |
| SNe Ia used | 46 | supernovae |
| SNe Ia calibrators | 42 | total |
| Cepheid dispersion | 0.130 | mag |
| Systematic uncertainty | 0.05 | mag (H₀ component) |
| Analysis variants tested | 67 | - |

---

**Document Status**: Complete technical summary of Riess et al. 2022 H₀ measurement. Suitable for researchers needing comprehensive understanding of local distance ladder methodology and Hubble tension implications.
