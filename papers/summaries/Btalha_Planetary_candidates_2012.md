# Planetary Candidates Observed by Kepler III: Analysis of the First 16 Months of Data

**Authors**: Batalha, M.C. et al.
**Year**: 2012
**Journal/Source**: ApJS
**Pages**: 40
**PDF**: papers/Btalha_Planetary_candidates_2012.pdf

---

## What This Paper Does

Presents 1091 new exoplanet candidates identified from Kepler photometry data (Q1-Q6: first 16 months of observations), representing an 88% increase over the previous February 2011 catalog. Includes complete characterization of planet candidate properties: orbital periods, sizes, equilibrium temperatures, and semi-major axes. Provides updated stellar characterizations and introduces new analysis methods for detecting shallow transits and mitigating false positives.

---

## Key Methods and Techniques

**Transit Detection Pipeline:**
- Nearly 5,000 transit candidate events evaluated
- Light curve modeling with multiple vetting procedures to eliminate false positives
- Box Least-Squares (BLS) detection method after primary event filtering
- Multi-quarter TPS (Transiting Planet Search) functionality stitches data across quarters

**Stellar Characterization:**
- Kepler Input Catalog (KIC) data cross-referenced with updated properties
- Yonsei-Yale stellar evolution models via chi-squared minimization: χ² = (δT_eff/σ)² + (δlog g/σ)² + (δ[Fe/H]/σ)²
- Three characterization methods: Kepler Input Catalog, high-resolution spectroscopy (SME analysis), and Stellar Parameter Classification (SPC)
- Surface gravity/temperature from spectroscopy improves stellar radius estimates

**Planet Parameter Derivation:**
- Planet radius R_p = (R_p/R_*) × R_* (Earth-radii units)
- Semi-major axis from Kepler's third law: a = (P²M_*/4π²)^(1/3)
- Equilibrium temperature: T_eq = T_eff(R_*/2a)^(1/2)[f(1-A_B)]^(1/4) with Bond albedo A_B = 0.30, f = 1 (full heat circulation)
- Combined Differential Photometric Precision (CDPP) measures photometric noise on 6-hour timescales

**Period Aliasing Detection:**
- Compares transit depths at 3rd/4th transits to detect false orbital periods
- Example: KOI-1445.02 period corrected from 54 days to 18 days (factor of three error)

---

## Main Results

**Discovery Statistics:**
- 1091 new planet candidates (88% increase from B11 catalog of 1,235)
- 2321 cumulative candidates across 1790 unique host stars
- 365 stars host multiple candidates; 896 of 2321 candidates are in multi-planet systems
- 17% of stars host multiple transiting planets (increased from 17% to 20%)
- 8 single-transit events excluded from main catalog

**Candidate Demographics:**
- **By size (excluding 17 largest candidates >15R_⊕):**
  - Earth-size (R_p < 1.25R_⊕): 196 candidates
  - Super-Earth (1.25R_⊕ ≤ R_p < 2R_⊕): 416 candidates
  - Neptune-size (2R_⊕ ≤ R_p < 6R_⊕): 421 candidates
  - Jupiter-size (6R_⊕ ≤ R_p < 15R_⊕): 41 candidates
- **Over 91% of new candidates smaller than Neptune** (cf. 73% in B11 catalog)
- Transit depths: 20 ppm to 20 parts-per-thousand
- Equilibrium temperatures: 200–3800 K
- Orbital periods: 0.5 days to ~500 days

**Size/Period Distribution Gains:**
- 197% growth in candidates <2R_⊕ vs. 52% for >2R_⊕
- 123% growth for periods >50 days vs. 85% for periods <50 days
- Gains exceed predictions (Table 7)—even regions expected complete show new candidates

**Multiple Planet Systems:**
- 302 new multi-system candidates identified
- 245 two-planet systems, 84 three-planet, 27 four-planet, 8 five-planet, 1 six-planet (Kepler-11)
- ~98% of multi-system candidates are bona fide planets (high reliability)
- Paucity of short-period (P<10 days) giant planets in multiples

**Habitable Zone Candidates:**
- 46 new candidates in HZ temperature range (180–310 K)
- 25 with equilibrium temperatures between 185–303 K
- Example: KOI-2124.01 smallest viable candidate in this range
- Definition: equilibrium temperature between 273–373 K (liquid water range)
- **Caveat:** Static thermal model ignores atmospheric warming; estimates may overestimate habitability

---

## Key Equations and Formulas

**1. Stellar Parameter Matching (Yonsei-Yale Models):**
```
χ² = (δT_eff/σ_Teff)² + (δlog g/σ_logg)² + (δ[Fe/H]/σ_[Fe/H])²
```
Constraints: σ_Teff = 200 K, σ_logg = 0.3, σ_[Fe/H] = 0.4; modeled age < 14 Gyr

**2. Equilibrium Temperature (Gray Body):**
```
T_eq = T_eff(R_*/2a)^(1/2)[f(1-A_B)]^(1/4)
```
- T_eff, R_* = star properties
- a = semi-major axis
- f = circulation factor (f=1 for full circulation)
- A_B = Bond albedo (assumed 0.30)

**3. Semi-Major Axis (Kepler's Third Law):**
```
a = (P²M_*/4π²)^(1/3)
```
Derived from orbital period P and stellar mass M_*

**4. Planet Radius:**
```
R_p = (R_p/R_*) × R_*
```
Reduced radius from light curve modeling multiplied by stellar radius

---

## Limitations and Caveats

**Stellar Characterization:**
- Kepler Input Catalog contains unphysical populations (e.g., G-type stars with log g ≈ 5)
- Spectroscopic follow-up on 49 stars reveals updated parameters; 21 stars lack spectroscopic data
- Surface gravity estimates in log g ≈ 4.1, T_eff ≈ 5000 K region highly uncertain
- Stellar radius updates alter planet radius significantly

**Planet Candidate Quality:**
- 17 candidates >15R_⊕ likely stellar companions, not planets
- Single-transit candidates excluded (higher false positive rate)
- Period aliasing issues remain; low-SNR periods require further observations
- No comprehensive false-positive removal from B11 catalog yet

**Habitability Estimates:**
- Equilibrium temperature calculation assumes gray-body thermal model
- Ignores atmospheric warming effects (greenhouse): may overestimate habitability
- HZ definitions variable: 273–373 K (water freezing/boiling) or 185–303 K (revised models)
- Stellar characterization errors propagate to planet radius → temperature uncertainties
- Examples: KOI-326, KOI-364, KOI-1026 require improved stellar characterization

**Detection Incompleteness:**
- Multiple Event Statistic (MES) distribution shows turnover at MES ≈ 9.7, suggesting incompleteness at shallow transit depths
- Observed gains exceed expectations from sensitivity increase alone
- Pipeline improvements (multi-quarter TPS) enable detection of previously missed transits

---

## Connections to Other Work

**Prior Kepler Catalogs:**
- Borucki et al. (2011a): First multiple systems
- Batalha et al. (2010b): B11 catalog (1,235 candidates)
- Q1-Q6 analysis supersedes earlier releases with improved pipeline and stellar data

**Supporting Observations:**
- Kepler Follow-up Observation Program: High-resolution spectroscopy via Shane 3-m, Tillinghast 1.5-m, Harlan Smith 2.7-m, Nordic 2.5-m, Keck 10-m
- Doyle et al. (2011), Fabrycky et al. (2012): Detailed multi-system characterization
- Lissauer et al. (2011a, 2012): Transit Timing Variations (TTVs) and mass determinations; statistical analysis of multiples

**Citizen Science:**
- Planet Hunters (PlanetHunters.org): Found 4 initial Q1 candidates (KOI 1725.01, 1726.01, 1727.01, 1728.01)
- 9 additional candidates in Q1-Q2 independently identified by both pipelines and citizen scientists
- Over 100,000 users made >10 million classifications

**External Frameworks:**
- Yousei-Yale stellar evolution models (Demarque et al. 2004)
- Howard et al. (2011): Power-law planet size distributions
- Seager & Mallén-Ornelas (2003): Stellar density from transit observations

---

## Open Questions / Future Work

**Incompleteness Analysis:**
- Further pipeline improvements underway; expected to yield additional detections
- MES distribution turnover suggests shallow-transit regime incomplete
- Detailed completeness analysis in progress

**Period Aliasing:**
- Ambiguities remain for low-SNR candidates
- Example: 2-3 observed transits may belong to different planets, different periods, or blended eclipsing binaries
- Additional observations required for unique solution determination

**Stellar Characterization:**
- 21 HZ candidates lack spectroscopic follow-up
- Improved stellar radii critical for reliable planet characterization
- Programs expanding follow-up capability

**False Positive Validation:**
- Comprehensive removal of false positives from B11 catalog deferred to future work
- Exceptions noted (KOI-589.01, KOI-111.04); candidates marked with low confidence
- Known false positives flagged in catalog for monitoring

**Habitable Zone Refinement:**
- Atmospheric modeling to improve HZ boundaries
- Distinguishing between gray-body and realistic atmospheres
- Validation of small planet detections via radial velocity confirmation

**Multi-System Dynamics:**
- TTVs used to constrain masses (5 Kepler-11 planets characterized)
- Continued modeling of dynamical interactions
- Architecture analysis for paucity of short-period giant planets

---

## Relevance to RV/Transit Research

**For Radial Velocity Studies:**
- 1091 new candidates provide targets for RV mass measurements
- Multiple-system candidates particularly reliable (high confirmation rate)
- TTVs enable mass determination without RV data (5 confirmed masses from Kepler-11)
- Host star characterization essential: stellar mass directly affects derived planet masses

**For Transit Depth Analysis:**
- Stellar radius refinements alter inferred planet radii by factor of 2-3 (impact proportional to stellar characterization uncertainty)
- Shallow transit detection improvements expand accessible parameter space
- CDPP values enable prediction of detection thresholds for future observations

**For Occurrence Rate Studies:**
- Observed gains (197% for small planets) exceed simple sensitivity expectations
- Suggests underlying planet population differs from prior models
- Power-law size distributions may not apply universally
- Incompleteness at detection threshold requires careful modeling

**For Exoplanet Demographics:**
- Dominance of sub-Neptune planets challenges formation models
- Paucity of short-period giants in multiples constrains migration mechanisms
- Earth-size planet candidates (196) enable first statistical study of terrestrial planet abundance

---

## Detailed Section Notes

**Section 1 (Introduction):**
Sets context within Kepler mission timeline. First 16 months (Q1-Q6) represented highest data quality; Q1-Q5 previously analyzed in B11 catalog (Batalha et al. 2011). New analysis incorporates Q6 and refined pipeline methodology.

**Section 2 (Target Selection):**
Kepler sample: ~150,000 stars, primarily G/K-type main-sequence dwarfs. Planet candidates identified via automated TPS pipeline; false positives vetted using photometric, statistical, and spectroscopic metrics.

**Section 3 (Data Processing):**
- Systematic error correction and sinusoidal feature removal
- Pre-search whitening removes long-period stellar variability
- Multi-quarter stitching (TPS SOC v7.0+) major improvement over B11 analysis
- Box BLS detection on filtered light curves

**Section 4 (Vetting Procedures):**
Multiple Event Statistic (MES) thresholding eliminates stellar eclipsing binaries and systematics. Period aliasing detection via odd/even depth comparisons. Depth ratio tests for 3rd/4th transits prevent period misidentification.

**Section 5 (Stellar/Derived Parameters):**
- Updated Input Catalog via Yonsei-Yale model matching
- Spectroscopic refinements for 49 stars
- SPC analysis for 35 stars
- Reduced gravity corrections for 21 remaining stars (large uncertainties expected)

**Section 6 (Distributions):**
Demonstrates progressive discovery of smaller planets at longer periods. B11 showed >73% Neptune-size; current sample >91% sub-Neptune. Growth primarily driven by pipeline improvements (multi-quarter TPS), not observation duration.

**Section 7.1 (Growth Analysis):**
Observed gains (197% for R<2R_⊕) significantly exceed predictions from sensitivity increase alone. Systematic comparison using detection probability grids accounting for geometric alignment probability.

**Section 7.2 (Multiple Systems):**
302 new multi-system candidates identified via secondary search. Multiplicities enable dynamical constraints. Lissauer et al. (2012) statistical analysis: ~98% of multi-system candidates are bona fide planets. Absence of short-period giants in multiples notable.

**Section 7.3 (Habitable Zone):**
46 candidates in HZ temperature range. Define HZ boundaries at 273-373 K (water freeze-boil) with caveats. Figure 10 displays 25 candidates in narrower 185-303 K range for conservative habitability assessment.

**Section 7.4 (Citizen Science):**
Planet Hunters citizen science tool yielded 4 Q1 candidates and 9 additional Q1-Q2 discoveries independently confirmed by pipeline. Demonstrates complementary value of human pattern recognition and automated algorithms.

**Section 8 (Summary):**
Comprehensive overview of gains, demographics, and future directions. Emphasizes incompleteness still present (MES turnover), future improvements expected from pipeline refinements.

**Appendix A:**
Catalog notes: B11 candidates re-analyzed with identical methodology. Updated ephemerides where observations added. Period aliasing corrections documented. False positive exceptions (3 candidates) discussed individually.

---

## Mobile-Friendly Summary

**TL;DR:** 1091 new planet candidates from Kepler Q1-Q6 data. Over 91% are sub-Neptune in size. Key advances: improved light curve processing (multi-quarter stitching), better stellar characterization, 46 in habitable zone. Main limitation: catalog still incomplete at shallow transit depths, especially for long-period planets.
