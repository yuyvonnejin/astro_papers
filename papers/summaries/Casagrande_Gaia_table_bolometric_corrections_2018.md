# On the Use of Gaia Magnitudes and New Tables of Bolometric Corrections

**Authors**: L. Casagrande, Don A. VandenBerg
**Year**: 2018
**Journal/Source**: Monthly Notices of the Royal Astronomical Society
**Pages**: 5
**PDF**: papers/Casagrande_Gaia_table_bolometric_corrections_2018.pdf

---

## What This Paper Does

This paper provides comprehensive Gaia photometric calibrations and bolometric corrections (BCs) for stellar characterization. It extends prior work on synthetic colors and BCs by:

- Generating Gaia GBP, G, and GRP synthetic photometry for the entire MARCS stellar model grid
- Validating performance against HST CALSPEC space-based spectrophotometry
- Identifying a magnitude-dependent offset in Gaia DR2 G magnitudes
- Providing easy-to-use interpolation routines for stellar parameter dependencies
- Supplying calibration data for the Sun and Vega in Gaia bands
- Delivering temperature-dependent extinction coefficients

**Core insight**: Bolometric correction uncertainty, not parallax precision, will be the main limiting factor for determining luminosities of many Gaia stars.

---

## Key Methods and Techniques

### Gaia Photometry Definition
Gaia magnitudes computed using:
- **Equation 1**: mζ = −2.5 log Ī_ζ + ZP_ζ (instrumental to observed magnitude conversion)
- **Equation 2**: Weighted mean flux integration over bandpass using CALSPEC calibrated stellar spectra

### Three Magnitude Realizations
1. **Gaia-pro**: Processed (used in DR2 publication)
2. **Gaia-rev**: Revised transmission curves and zero-points
3. **Gaia-DR2**: Hybrid approach accounting for Gaia Collaboration recommendations

### Validation Strategy
- Compared synthetic photometry with CALSPEC composite stellar spectra
- Used 109 CALSPEC stars with STIS observations (covering Gaia bandpasses)
- Applied quality filters: Gold sources only, no variables, low flux excess
- Included Monte Carlo uncertainty propagation from both CALSPEC and Gaia errors

### Interpolation Approach
- Built on MARCS grid stellar models (Gustafsson et al. 2008)
- Interpolates over: Teff, log g, [Fe/H], [α/Fe], E(B−V)
- Tests bolometric flux recovery using spectrophotometric standards

---

## Main Results

### Critical Finding: G Magnitude Offset
- **Magnitude-dependent trend** discovered in Gaia G band (not in GBP or GRP)
- **Magnitude range affected**: 6 ≤ G ≤ 16.5 mag
- **Magnitude of offset**: ~30 mmag over 10 magnitudes (brighter than CALSPEC)
- **Correction formula** (Eq. 3): G_corr = 0.0505 + 0.9966G
- **Significance**: ~5σ detection; likely stems from Gaia G-band processing, not CALSPEC drift
- **Implications**: Must be applied for high-accuracy investigations

### Bolometric Correction Performance
- **G and GRP bands**: Recover bolometric fluxes to 1-2% precision (~0.01-0.02 mag for F/G dwarfs)
- **GBP band**: Larger offset and scatter due to MARCS model degradation in blue
- **Recommended practice**: Average multiple bands when possible for improved accuracy

### Solar and Vega Calibration Data
- **Sun** (Vega system): G = −26.90, MG = 4.67, (GBP−G) = 0.33, (G−GRP) = 0.49
- **Vega** (Vega system): G = 0.03, (GBP−G) = 0.005, (G−GRP) = 0.01
- Derived from multiple CALSPEC spectral templates; agreement at few mmag level
- Robust across different Gaia zero-point realizations

### Extinction Coefficients
Provided for 5250 ≤ Teff ≤ 7000 K with temperature and metallicity dependence:
- **G filter**: Mean RG = 2.740; linear fit coefficients provided
- **GBP filter**: Mean RGB = 3.374 (steeper extinction)
- **GRP filter**: Mean RG = 2.035 (lower extinction)

---

## Key Equations and Formulas

**Gaia magnitude definition**:
```
mζ = −2.5 log Ī_ζ + ZP_ζ
```

**Weighted flux calculation**:
```
Ī_ζ = (PA / 10^9 hc) ∫ f_λ T_ζ dλ
```

**G magnitude correction** (Eq. 3):
```
G_corr = 0.0505 + 0.9966G  [6 ≤ G ≤ 16.5]
```

**Extinction coefficient linear fit**:
```
R_ζ = a₀ + T₄(a₁ + a₂T₄) + a₃[Fe/H]
where T₄ = 10^−4 T_eff
```

**Luminosity uncertainty budget**:
- Parallax error contribution: 2σω/ω
- BC uncertainty contribution: 0.4 ln(10) σBC
- Reddening contribution: 0.4 ln(10) R_ζ σE(B−V)
- Magnitude contribution: 0.4 ln(10) σζ (negligible at mmag level)

**Dominance criterion**: BCs dominate luminosity error when σBC ≥ 2.2 σω/ω (i.e., parallax better than 0.5%)

---

## Limitations and Caveats

### MARCS Model Limitations
- Performance degrades toward blue and UV spectral regions
- Stellar fluxes have stronger parameter dependence in blue
- Affects GBP band accuracy more than G or GRP

### Gaia G Magnitude Issues
- Magnitude-dependent offset extends from ~6 to 16.5 mag
- Saturation effects at G < 4 (brightens trend)
- Unknown whether offset extends fainter than 16.5 mag
- Origin of offset remains uncertain (likely instrumental)

### Bolometric Correction Uncertainties
- 1-2% precision typical; 0.01-0.02 mag for F/G dwarfs
- Requires prior knowledge of accurate stellar parameters
- Different parameter distributions affect BC projections
- ~2.5-7.5% luminosity floor from reddening when σE(B−V) = 0.01-0.03 mag

### BC Zero-Point Ambiguity
- BC zero-point arbitrary but must be consistent
- MARCS grid provides unambiguous zero-point; useful for synthetic-observational matching
- Users must ensure consistency when combining sources

---

## Connections to Other Work

### Prior Work Referenced
- **Paper I & II** (Casagrande & VandenBerg 2014, 2018): Foundational BC work for other photometric systems
- **MARCS library** (Gustafsson et al. 2008): Theoretical stellar flux basis
- **CALSPEC** (Bohlin 2014): HST space-based spectrophotometry standard (~percent-level accuracy)
- **Gaia DR2 publications** (Evans et al. 2018; Gaia Collaboration 2018a,b): Zero-point calibrations and photometric system

### Related Photometric Work
- Solar twins method (Meléndez et al. 2010; Ramírez et al. 2012): Alternative solar color determination
- Extinction laws (Cardelli et al. 1989): Standard parametrization used throughout

### Applications
- Stellar fundamental parameters (Teff, log g, [Fe/H])
- H-R diagram and CMD studies
- Distance indicators calibration
- Luminosity determinations for billion Gaia sources

---

## Open Questions / Future Work

1. **G magnitude offset origin**: Understanding physical/instrumental cause of magnitude-dependent trend
2. **Fainter limits**: Does G magnitude offset extend beyond 16.5 mag? Requires fainter spectrophotometric standards
3. **MARCS improvements**: Better theoretical flux predictions, especially in blue and UV
4. **Parameter dependencies**: Explore broader stellar parameter space beyond F/G dwarfs (Paper II limited scope)
5. **Blended sources**: Effects of crowding and multiplicity on BC recovery (already noted via flux excess factors)
6. **Extended BC grids**: May include additional photometric systems and broader metallicity/alpha ranges

---

## Relevance to RV/Transit Research

### Direct Applications
- **Stellar characterization**: BCs enable accurate luminosity determination from Gaia photometry, essential for radius estimates in transit studies
- **Distance precision**: G magnitude correction improves parallax-derived distances, critical for transit depth and stellar parameters
- **Extinction correction**: Temperature-dependent extinction coefficients essential for dereddened colors in crowded fields

### Indirect Support
- **Fundamental parameters**: Reliable Teff, log g, [Fe/H] from photometric calibrations improve RV/stellar mass determinations
- **Target vetting**: Gaia photometry quality assessment (via BC consistency checks) helps identify reliable targets
- **Population studies**: Extinction coefficients enable accurate luminosity distances for RV survey samples

### Caveats for RV Work
- G magnitude offset (~30 mmag over 10 mag) translates to ~1.5% distance error
- BC uncertainty (1-2%) compounds with parallax precision to set luminosity floor
- Blue colors (GBP) have larger BC uncertainties; consider using redder bands (G, GRP) when available

---

## Detailed Section Notes

### Section 1: Introduction
- Gaia DR2 provides ~1.5 billion sources with photometry
- Reliable BCs critical prerequisite for stellar studies and luminosity determinations
- Extends Casagrande & VandenBerg (2014, 2018) work to Gaia system
- First comprehensive treatment of Gaia synthetic photometry from stellar models

### Section 2: The Gaia System
- **2.1 Zero-point validation**: CALSPEC comparison reveals G-band magnitude-dependent offset
  - GBP and GRP: few mmag residuals, no magnitude trends
  - G band: clear drift with ~30 mmag total offset over 6-16.5 mag range
  - Significance: ~5σ when accounting for flux and magnitude uncertainties
  - Correction provided for high-precision work
  - Saturation noted at G < 4 mag from other studies

### Section 3: Bolometric Corrections
- **Error budget analysis** shows BC uncertainty dominates parallax error when σBC ≥ 2.2 σω/ω
- **At sub-0.5% parallax precision** (achievable with Gaia), BC accuracy of ~0.01 mag becomes limiting
- **Figure 3**: Illustrates interplay of parallax, BC, reddening uncertainties for luminosity precision
- G and GRP bands generally superior to GBP for flux recovery
- G magnitude offset (Eq. 3) improves but doesn't perfectly resolve BC discrepancies

### Section 4: Colors of Sun and Vega
- **Solar colors** provide anchor point for photometric calibrations
- **Multiple spectral templates** tested; agreement at few mmag validates robustness
- **Vega magnitudes** slightly offset from nominal zero-point (0.03 mag in G) due to CALSPEC vs. Gaia flux calibration differences
- **Extinction coefficients** (Table 2) enable reliable reddening corrections across parameter space
- Linear fits valid for F/G dwarf temperature range; users can interpolate for specific Teff and [Fe/H]

### Section 5: Conclusions
- Gaia photometry paradigm shift for stellar astronomy; must be accompanied by reliable BC estimates
- Three sets of synthetic photometry provided to accommodate different uses and validation approaches
- G magnitude offset identified as potential systematic for distance indicators; correction supplied
- BC uncertainties dominate luminosity precision when parallaxes exceed 0.5% accuracy
- All routines and scripts updated on GitHub for community use

---

## Data Products Provided

**Available via GitHub** (github.com/casaluca/bolometric-corrections):
- Gaia GBP, G, GRP synthetic photometry for entire MARCS grid
- Easy-to-use interpolation scripts for arbitrary stellar parameters
- Solar and Vega calibration data in multiple magnitude systems
- Temperature-dependent extinction coefficients and linear fit coefficients
- Documentation and usage examples (Appendix A of Paper II)

**Three magnitude realizations**: Gaia-pro, Gaia-rev, Gaia-DR2 (recommended for DR2 data)

---

## Summary in One Sentence

This paper provides Gaia photometric calibrations, bolometric corrections, and identification of a magnitude-dependent G-band offset that will enable accurate stellar luminosity and radius determinations for billions of Gaia sources, with BCs becoming the dominant source of uncertainty for sub-0.5% parallax precision.
