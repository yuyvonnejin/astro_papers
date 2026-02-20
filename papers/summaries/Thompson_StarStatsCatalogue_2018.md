# The Kepler Object of Interest (KOI) Catalog and Stellar Properties: Data Release 25 (DR25)

**Authors**: S. E. Thompson et al. | **Year**: 2018 | **Journal/Source**: ApJS, 235(3):38 | **Pages**: 1-48 | **PDF**: papers/Thompson_StarStatsCatalogue_2018.pdf

---

## What This Paper Does

This paper presents DR25 of the Kepler KOI catalog, characterizing stellar properties and reliability metrics for ~8,000 exoplanet candidates observed by NASA's Kepler Space Telescope. The primary contribution is a complete statistical framework for understanding candidate completeness, reliability, and false positive rates over the mission's 4-year observation period. The catalog is designed to support occurrence rate calculations for terrestrial and Earth-sized planets.

**Key Achievement**: Provides the first comprehensive characterization of KOI catalog completeness and reliability, enabling rigorous occurrence rate studies at the detection limit.

---

## Key Methods and Techniques

### Robovetter Automated Vetting System
- Automated pipeline for candidate disposition (confirmed or false positive)
- Two main detrending approaches: ALT (Automatic Light Trend) and DV (Data Validation)
- Applies quantitative metrics to replace subjective human review

### Robovetter Metrics (Appendix A):
1. **Two Robovetter Detrending** - ALT and DV detrendencies
2. **Secondary Eclipse Detection** - Identifies EBs with clear secondary transits
3. **Vetting Thresholds** - Score cuts for disposition

### Pipeline Detection Efficiency (PDE)
- Measured via pixel-level transit injection tests
- Simulated transits recovered by Kepler Pipeline and Robovetter
- Average detection efficiency: varies 5-10% across MES range

### Astrophysical Reliability Assessment
- Inverted and scrambled light curves for false positive probability estimation
- Transit detection at off-center locations to evaluate robustness
- Accounts for stellar/instrumental noise vs. genuine transit signals

### Individual Transit Metrics (Section A.3.7):
- **Rubble Metric** - Cleans fragmented transits from missing Kepler cadences
- **Marshall Transit Shape** - Gaussian process fits to identify non-transit shapes
- **Classes Metric** - SES artifact quantification for signal uniqueness
- **Skye Image Artifacts** - Rolling band pattern detection (CCD temperature artifacts)
- **Zuma Negative Significance** - Validates flux decrements only
- **Tracker Ephemeris Slip** - Time difference tracking between TPS/DV ephemerides

---

## Main Results

### KOI Population Statistics
- **219 new planetary candidates** identified in final search
- **2 new multi-planet systems** (KOI-82.06, KOI-2926.05)
- **10 new high-reliability, super-Earth, habitable zone candidates**

### Disposition Changes
- **4 KOIs** moved into habitable zone (confirmed planets)
- **2 KOIs** (Kepler-296f, Kepler-1535b) moved outside HZ
- **Kepler-50b, 62f, 288c** and others dispositioned or moved

### Detection Completeness
- FGK stars are **quitter than giant stars** (closer together) per DR25
- Robovetter successfully identifies 95%+ complete low-MES candidate sample
- **High-reliability subset** (disposition score optimizations) achieves better false alarm rate separation

### Occurrence Rate Foundation
- Catalog designed for occurrence rate studies at 90-day orbital periods
- Completeness and reliability balanced for 1000-day searches
- Enables accurate frequency measurements of terrestrial-size planets around sun-like stars

---

## Key Equations and Formulas

### Period Matching for Secondary Eclipses (A.2):
$$\Delta P = \frac{P_A - P_B}{P_A}$$

$$\Delta P' = |\Delta P - \text{rint}(\Delta P)|$$

$$\sigma_P = \sqrt{2} \cdot \text{erfcinv}(\Delta P')$$

Where $P_A$ (shorter period), $P_B$ (longer period), rint (round), erfcinv (inverse complementary error)

### Sine Wave Event Evaluation (A.3.2):
$$F A_1 = \sqrt{2} \cdot \text{erfcinv}\left(\frac{T_{dur}}{P \cdot N_{TCE}}\right)$$

$$F A_2 = \sqrt{2} \cdot \text{erfcinv}\left(\frac{T_{dur}}{P}\right)$$

Decision metrics:
$$MS_1 = FA_1 - \sigma_{DV}/F_{Red}$$
$$MS_2 = FA_2 - (\sigma_{PA} - \sigma_{Ter})$$
$$MS_3 = FA_2 - (\sigma_{PA} - \sigma_{pos})$$

### Sine Wave Event Classes:
- $C_t = \min(\Delta_t, \Delta_{trans}/\Delta_{trans}$

### Marshall Transit Shape Gaussian Process:
$$G(t|A,\ell,t) = y_0 + S(t)$$
$$G(t|A,\ell) = y_0 + S(t)(1 - \exp 3t)$$

Where $S(t) = \frac{d}{1 + e^{\gamma(t-t_0)}}$

### Rubble Metric - Cadence Completeness:
- Threshold: 0.75 for DR25 KOI catalog
- Divides Kepler cadences by regular 29.42 min duration

### Skye Image Artifacts (A.3.4):
$$\text{threshold} = R + N \cdot \sqrt{R}$$

Where $R$ = average number of transits, $N$ = 3.0 (chosen empirically)

---

## Limitations and Caveats

### Stellar Parameter Uncertainties
- Gaia parallax uncertainties (~27%) cause planet radius errors
- Unaccounted background eclipsing binaries affect catalog completeness
- DR25 stellar radii may differ from other references (e.g., Jenkins et al. 2015) by ~2-sigma

### Detection Limitations
- **False Negatives**: Catalog reliability ~100%, but completeness has limitations
- **Small Planets**: Smallest planets at longest periods most susceptible to missed transits
- **Background Eclipsing Binaries**: May cause planet radii to be larger than reality
- **Instrumental Artifacts**: Rolling band noise, CCD temperature artifacts complicate classification

### Robovetter Reliability
- Does NOT include astrophysical reliability for all metrics
- Many false positives not detected by inverted/scrambled curves
- Systematic noise events can mimic transits; these often labeled as PCs

### Transit Detection Issues
- Some transits missing from light curves (cosmic ray hits, Kepler data gaps)
- Transits on background sources dilute signal
- Vetting process sometimes misses offset eclipsing binaries
- Significant Gaia dilution (>50%) lowers catalog reliability for occurrence rates

### Completeness Trade-offs
- High completeness (low false alarm rate) vs. catalog reliability balance required
- Disposition score designed to identify most reliable candidates
- For occurrence rates, must consider effect on all searched stars, not just planet hosts

---

## Connections to Other Work

### Kepler Mission Products
- **Kepler Input Catalog (KIC)**: Provides initial target selection
- **Kepler Pipeline**: Detects TCEs (Threshold Crossing Events) automatically
- **Data Validation (DV)**: Full transit fitting and false positive tests
- **Robovetter** (Coughlin 2017): Automated vetting pipeline central to DR25

### Related Catalogs
- **DR24 KOIs** (Morton et al. 2016): Previous incarnation with different disposition criteria
- **TCERT Vetting Reports** (Coughlin et al. 2017a,b): Independent vetting analysis
- **False Positive Probabilities** (Bryson & Morton 2017): Astrophysical reliability metrics
- **Mathur et al. (2017)**: Stellar parameters (temperature, radius) used for planet characterization

### Detection Efficiency Context
- Kepler Pipeline detection efficiency (Christiansen 2015, 2017)
- Pixel-level transit injection tests (Christiansen et al. 2017)
- Comparison to Robovetter effectiveness (Coughlin 2017)

### Occurrence Rate Framework
- Requires completeness/reliability balance for 90+ day mission
- Terrestrial-size planets at Earth-like isolation flux studied
- Foundation for claims about occurrence rates of planets ≤ 1 Earth radius around Sun-like stars

---

## Open Questions / Future Work

### High-Priority Improvements
1. **Stellar Parameter Refinement**: Address Gaia parallax errors (27% uncertainty)
2. **Background Eclipsing Binary Identification**: Deep-dive into eclipsing binary contamination
3. **Occurrence Rate Calculations**: Expected to change as follow-up observations increase
4. **Multi-planet System Analysis**: 219 new candidates await confirmation

### Known Limitations to Address
- High-resolution imaging needed to identify background stars (Furlan et al. 2017)
- Systematic noise identification for improved transit recognition
- Rubble metric improvements for fragmented transit recovery
- Rolling band artifact filtering for CCD temperature systematicss

### Future Kepler-like Missions
- TESS (Ricker et al. 2015) and PLATO (Rauer et al. 2016)
- Methods developed here applicable to next-generation surveys
- Robovetter metrics and reliability framework transferable

---

## Relevance to RV/Transit Research

### Transit Detection Framework
- **Comprehensive vetting pipeline** model applicable to other transit surveys
- **Robovetter metrics** quantify signal quality without human bias
- **False positive identification** robust against instrumental noise

### Occurrence Rate Foundation
- Critical for determining **frequency of terrestrial planets** in habitable zones
- Enables **statistical comparison** with RV planet populations
- Provides **completeness-corrected sample** for demographic studies

### Stellar Characterization
- DR25 provides **precisely characterized star sample** for follow-up RV studies
- **Gaia refinements** enable better planet mass estimates
- **Stellar activity measurements** help constrain RV noise sources

### Exoplanet Demographics
- Establishes baseline for **small planet occurrence rates** (~1 Earth-radius, 200-400 day periods)
- Habitable zone candidates provide **targets for RV confirmation**
- Multi-planet systems enable orbital dynamics studies

---

## Detailed Section Notes

### 1. Introduction (Pages 1-3)
- Kepler mission observed 150,000+ stars; DR25 represents cumulative vetting improvement
- Previous catalogs (DR24, earlier releases) lacked quantitative completeness/reliability metrics
- This paper bridges that gap with automated Robovetter system

### 2. The KOI Catalog Overview (Pages 4-6)
- ~8,000 KOIs from 4 years of Kepler observation
- Disposition based on Robovetter scores (not subjective human review)
- Two main categories: Confirmed Planets (CP) and False Positives (FP)
- High-reliability subset selected for specific science goals

### 3. Stellar Properties & Catalog Selection (Pages 7-10)
- Kepler Input Catalog (KIC) provides initial parameters
- DR25 updates with improved stellar parameters (Mathur et al. 2017)
- Gaia parallax uncertainties propagate to planet radii
- Habitable zone boundaries recalculated for confirmed planets

### 4. Robovetter System Details (Pages 11-23)
- **ALT Detrending**: Automatic Light Trend removal for variable stars
- **DV Detrending**: Data Validation pipeline detrending
- **Period Matching**: Identifies eclipsing binaries and secondary eclipses
- **Sine Wave Event Evaluation (SWEE)**: Tests for sinusoidal false positives
- **Model-Shift Uniqueness**: Identifies quasi-periodic signals masquerading as transits
- **Non-Transit-Like Flowchart** (Figure 16): Decision tree for disposition

### 5. Individual Transit Metrics (Pages 23-32)
- **Rubble**: Identifies fragmented transits from data gaps
- **Marshall**: Fits out-of-transit variability to identify non-transit shapes
- **Classes**: Quantifies SES time series peak shapes
- **Skye**: Detects rolling band artifacts from CCD temperature changes
- **Zuma**: Validates only flux decrements (excludes flux increases)
- **Tracker**: Measures ephemeris slip between TPS/DV detections

### 6. Pipeline Detection Efficiency (Pages 33-35)
- Pixel-level transit injections quantify PDE
- Average efficiency: ~70% at MES=7.1 for FGK stars
- Robovetter successfully recovers most injected signals
- Detection efficiency drops 5-10% due to injection-dependent variations

### 7. Caveats & Reliability (Pages 34-35)
- Astrophysical reliability NOT included in most metrics
- False positives from background eclipsing binaries (undetected)
- Incomplete stellar activity characterization
- Uncertainties in stellar catalog limit confidence on planet parameters

### 8. Using DR25 for Occurrence Rate Calculations (Pages 35-36)
- Designed with completeness/reliability balanced for 90-day orbital periods
- Vetting process accounts for signals up to long periods
- Disposition score optimized for follow-up observation efficiency
- Users must understand systematic biases for accurate occurrence rate inference

### 9. Conclusions (Pages 36-37)
- DR25 enables rigorous occurrence rate measurements
- 219 new candidates; 10 new high-reliability super-Earth/HZ candidates
- Robovetter metrics improved uniformity and removed bias
- Catalog serves as foundation for next-generation exoplanet demographics

### Appendix A: Robovetter Metric Details (Pages 42-48)
- Comprehensive mathematical definitions of all metrics
- Detrending procedures (ALT, DV) explained
- Flowchart logic for false positive identification
- Individual transit metrics with thresholds and decision rules

---

## Summary Table: Key Mission Parameters

| Parameter | Value |
|-----------|-------|
| Total KOIs (DR25) | ~8,000 |
| Observation Period | 4 years |
| Target Stars | 150,000+ |
| New Candidates (DR25 search) | 219 |
| New Multi-planet Systems | 2 |
| High-reliability HZ Candidates | 10 |
| Avg. Pipeline Detection Efficiency (FGK) | ~70% (MES 7.1) |
| False Positive Rate (reliable sample) | ~5-10% |
| Robovetter Completeness (low-MES) | 95%+ |

---

**Final Note on Usability**: This catalog is production-ready for occurrence rate studies. Users should account for: (1) stellar parameter uncertainties from Gaia dilution, (2) undetected background eclipsing binary contamination, (3) stellar activity effects on small planet detection, and (4) systematics from rolling band and temperature artifacts. The Robovetter metrics and disposition framework represent the current state-of-the-art for automated exoplanet candidate vetting and serve as a model for TESS and future missions.