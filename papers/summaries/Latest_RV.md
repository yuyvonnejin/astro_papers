# Extreme Precision Radial Velocity Working Group Final Report

**Authors**: Extreme Precision Radial Velocity (EPRV) Working Group
**Year**: 2021 (July)
**Journal/Source**: NASA/NSF Strategic Initiative Report
**Pages**: 102
**PDF**: papers/Latest_RV.pdf

---

## What This Paper Does

Comprehensive roadmap for developing methods and facilities to measure masses of temperate terrestrial planets orbiting Sun-like stars using extreme precision radial velocity (EPRV) techniques. The Working Group was tasked by NASA and NSF to recommend ground-based program architectures capable of detecting Earth-analog exoplanets through radial velocity surveys, following National Academy of Science recommendations.

Key deliverable: **15-year implementation roadmap with three-stage development plan** spanning technology R&D, precursor surveys, and full EPRV survey capability.

---

## Key Methods and Techniques

### Radial Velocity Detection
- Measure stellar motion induced by orbiting planets via Doppler shift of spectral lines
- Target precision: ~10 cm/s (1 m/s = 1 meter/second velocity error threshold)
- Must detect Earth analogs around Sun-like stars in habitable zones

### Survey Architecture Analysis
- Evaluated 10 different telescope/spectrograph architecture concepts
- Simulated 10-year survey detecting Earth-mass planets around 101 "green star" targets
- Used signal-to-noise ratio (SNR) analysis: threshold SNR = 10 for successful detection
- 8 major telescope size classes modeled (1-m to 10-m apertures)

### Architecture Concepts Assessed
1. **Architecture I** - Existing plans (baseline)
2. **Architecture IIa** - Existing plans with new funds
3. **Architecture III** - 1×10 m + 1×8 m
4. **Architecture IV** - 8×4 m
5. **Architecture V** - 8×3 m (AO adaptive optics)
6. **Architecture VI** - 6×1 m arrays
7. **Architecture VII** - Novel technologies
8. **Architecture VIIIa/b** - Hybrid approaches

### Decision-Making Framework
- **Kepner-Tregoe methodology** applied systematically
- Evaluated trade spaces against defined criteria (Table 3-1)
- Weighted criteria by importance with consensus-based evaluation
- Assessed technical feasibility, survey capability, and programmatic requirements
- Risk matrices (consequence vs. likelihood) for each architecture

---

## Main Results

### Survey Simulation Outcomes
**Critical Finding**: Multiple architectures can detect Earth analogs with adequate SNR over 10 years, but success depends on:
- Stellar variability mitigation (most critical bottleneck)
- Telluric contamination correction
- Instrument precision achievement

**Detection Capability**:
- All simulated architectures detect Earth analogs in majority of target stars with several achieving full recovery
- Network of 6×2.4 m telescopes performs nearly equivalent to 4×3.5 m telescopes
- Larger apertures (10 m) offset by higher precision requirements

### Architecture Ranking (by total weighted score)
1. **Architecture VIIIa (Hybrid)** - Score: 932 (Best overall)
2. **Architecture VI (6×1 m arrays)** - Score: 879
3. **Architecture IV (8×4 m)** - Score: 840
4. **Architecture V (8×3 m AO)** - Score: 816
5. **Architecture IIb (4×4 m)** - Score: 831
6. **Architecture I (Existing Plans)** - Score: 254

**Risk Assessment Ranking** (lowest risk = best):
1. Architecture I - Risk score: 216
2. Architecture IIb - Risk score: 227
3. Architecture VI - Risk score: 230
4. Architecture VIIIa - Risk score: 243

### Cost Estimates (2020-21 dollars, rough order of magnitude)
| Architecture | Lower Bound ($M) | Upper Bound ($M) |
|---|---|---|
| I (6×2.4 m) | 364 | 407 |
| IIb (8×4 m) | 554 | 745 |
| IV (VIIIa + 2×25 m) | 576 | 837 |
| V (6×3 m AO) | 337 | 380 |
| VI (6×1 m Arrays) | 365 | 396 |
| VIIIa (Hybrid) | 456 | 637 |

**Key Finding**: Cost of comprehensive EPRV program comparable to MIDEX-class space mission (~$400-800M range)

### Requirement Assessment
- **M0a** (Feasibility by 2025): Multiple architectures likely meet stringent false discovery rate + small-mass precision requirements
- **M0b** (Demonstration by 2030): Only several architectures deemed "possible" or "likely"
- **Survey criteria**: All architectures show capability for precursor surveys and intermediate milestones
- **Knowledge capture**: All architectures score well on capturing lessons learned for future instruments

---

## Key Equations and Formulas

### Radial Velocity Detection Formula
**Doppler shift**: Δλ/λ = v/c
- Where v = stellar velocity due to planet
- c = speed of light
- Required precision: ~10 cm/s in RV measurements

### Detection Signal-to-Noise Ratio
**SNR for detection** based on spectral resolution, photon count, and measurement precision
- Minimum SNR threshold: 10 (adopted for feasibility)
- Function of: stellar magnitude, spectrograph efficiency, telescope aperture

### Cost Model Components
- Telescopes (aperture-dependent)
- Spectrographs (fiber-fed, bench-mounted systems)
- Auxiliary equipment (calibration sources, AO systems, computers)
- Operations (personnel, computing time)
- R&D and development phases

---

## Limitations and Caveats

### Key Assumptions (Optimistic)
- Stellar variability can be adequately characterized and mitigated
- Theoretical instrument concepts can be built and achieve design specifications
- Single Earth analog per star (reality: systems have multiple planets)
- Orbital periods determinable without aliasing
- Negligible observatory downtime
- Weather holds to historical rates (pessimistic given climate change)
- Atmospheric transparency at minimum air mass
- Moonlight/time allocation impacts uniform and predictable

### Key Assumptions (Pessimistic)
- No inter-observatory coordination across facilities
- Limited telescope pointing flexibility
- Existing sites only (no new geographic diversity)
- Site selection excludes eastern Europe/Asia options

### Model Limitations
1. **Stellar Variability**: Most critical unresolved problem; mitigation strategies still under development
2. **Cost Resolution**: Rough order of magnitude only; insufficient for detailed planning
3. **Telescope Costs**: Ignore site accessibility factors and infrastructure variations
4. **Spectrograph Costs**: Based on aperture; doesn't account for single-purpose vs. multipurpose design tradeoffs
5. **No contingency**: Excludes risk mitigation and uncertainty buffers
6. **Telluric Lines**: Assumed manageable correction across broad wavelength range
7. **Personnel**: Simplified staffing assumptions
8. **RV Data Extraction**: Doesn't account for potential challenges in different spectral types

### Unknown Factors
- Impact of additional planets in target systems on observation requirements
- CMOS detector performance vs. CCD reliability for EPRV applications
- Long-term grating availability and fabrication robustness

---

## Connections to Other Work

### Related Exoplanet Detection Methods
- **Transit photometry**: Complementary method; cannot measure planet masses alone
- **Direct imaging**: Limited to young, massive planets at wide separations
- **Astrometry**: Space-based alternatives; ground-based RV more mature

### Relevant Existing Instruments
- **HARPS/HARPS-N**: Current generation achieving ~1 m/s precision (Mayor et al. 2003; Cosentino et al. 2012)
- **ESPRESSO**: High-resolution spectrograph (~10 cm/s target; Pepe et al. 2010)
- **EXPRES**: Precision spectrograph development (Jurgenson et al. 2016)
- **MAROON-X**: Near-infrared capabilities (Seifahrt et al. 2018)
- **NEID**: Extreme precision instrument (Schwab et al. 2016)
- **PALomar Radial Velocity Instrument** (PARVI): Single-mode fiber technology
- **iLocater**: Fiber-fed alternative architecture (Crepp et al. 2016)

### Solar Physics Connections
- Sun-as-a-star observations critical baseline for understanding stellar variability
- Solar feed integration into multiple spectrographs (daily cadence recommended)
- Solar variability mitigation strategies directly applicable to other spectral types

### Supporting Analyses
- Luhn et al. (2021): Stellar variability implications for planet detection
- Ragozzine (2021): Multi-planet systems impact on observation requirements
- He, Ford & Ragozzine (2021): Detection methodology for low-mass planets

---

## Open Questions / Future Work

### Critical Research Needs (Stage 1: 5-year timeline)

**Stellar Variability**
- Quantify Sun-like star variability at 10 cm/s level across relevant timescales
- Develop and validate mitigation strategies translatable to other spectral types
- Determine required observing cadence and precision for stellar characterization

**Instrumentation**
- Validate solar feed concepts demonstrating >100 spectral resolution, SNR > 300, <50 cm/s stability
- Identify optimal grayscale spectrograph designs (gratings vs. other options)
- Confirm CMOS detector viability as CCD replacement
- Establish high-resolution spectrograph fabrication robustness

**Architecture Decisions**
- Retrofit vs. new-build cost/risk tradeoffs for existing telescopes
- Adaptive optics integration with fiber-fed spectrographs
- Single-mode fiber limitations for EPRV precision

**Telluric Contamination**
- Demonstrate mitigation over sufficiently broad spectral range
- Validate CRDS (Cavity Ring-Down Spectroscopy) approaches

### Stage 2-3 Development (5-15 years)
- Precursor survey validation on evolving target list
- Technology maturation through coordinated observations
- Personnel training pipeline development
- International collaboration frameworks

### Persistent Knowledge Gaps
- Comprehensive stellar physics understanding for variability correction
- RV data pipeline automation and algorithm development
- Statistical methods for low-mass planet detection
- Long-term instrument stability and calibration

---

## Relevance to RV/Transit Research

### Direct Impact
- **Complements transit surveys** (Kepler, TESS): RV provides mass measurements; transits provide radius
- **Mass-radius relations**: Essential for characterizing terrestrial planet composition and habitability
- **Dynamical interactions**: Multi-planet systems require coordinated RV and transit analysis

### Method Validation
- Establishes baseline for future RV technology development
- Quantifies stellar variability challenge (primary EPRV bottleneck)
- Develops mitigation strategies applicable to all RV studies

### Broader Exoplanet Context
- Enables census of Earth-mass planets in habitable zones
- Tests planet formation models through detailed characterization
- Feeds targets for future direct imaging and spectroscopic characterization

---

## Detailed Section Notes

### Executive Summary
- 10-month study by 50+ scientists and engineers
- Presented findings to NASA/NSF March 23, 2020
- Responds to National Academy ESS recommendation for strategic EPRV initiative

### Section 1: Introduction & Context
- ESA/NSF prioritized EPRV capability as critical for exoplanet science
- EPRV distinct from traditional RV surveys requiring unprecedented <10 cm/s precision
- Target population: Earth-mass planets in habitable zones around Sun-like stars (~1-10 AU)
- 101 green star target list identified (evolving reference sample)

### Section 2: Science Goals & Requirements
**Primary Goal**: Detect and characterize Earth analogs (M ≤ 1 Earth mass) in habitable zones

**Programmatic Requirements (Table 3-1)**:
- **M0a**: Feasibility demonstration by 2025 with well-characterized small false discovery rate and <10% mass precision for ≥1 Earth masses
- **M0b**: Capability demonstration by 2030 (prior to Decadal Survey)
- **M1a/M1b**: Precursor survey feasibility; knowledge of target star variability
- **M2**: Intermediate milestone on K dwarf detection capability by 2025
- **M4**: Capture knowledge from current/future instruments

**Desired Attributes (Table 3-2)** weighted by importance:
- W1: Maximize yellow stars on evolving target list (37 weight points)
- W2: Measure M-star terrestrial planet masses (37 points)
- W3: Use follow-up transiting planets for mass determination (37 points)
- W4: Validate stellar variability mitigation methods (16 points)
- W5: Schedule precursor surveys optimally (17 points)
- W6: Maximize impact on direct imaging missions (5 points)
- W7-W9: Probabilistic success, relative difficulty, broader impacts

### Section 3: Architecture Trade Space
- **8 major instrument concepts** evaluated systematically
- **Combined telescope aperture** ranges: 1×10 m to 8×3 m (AO) to 6×1 m arrays
- **Trade-offs**:
  - Single large telescope: high per-target SNR, limited cadence
  - Multiple medium telescopes: distributed observing, weather mitigation, higher logistics complexity
  - Arrays of small telescopes: synergistic capabilities, novel approaches (hybrid designs)

### Section 4: Architecture Survey Simulation
**Methodology**: Monte Carlo simulation of 10-year survey detecting Earth-mass planets around 101 target stars

**Key Inputs**:
- Spectrograph efficiency/resolution specifications
- SNR requirements per visit (function of target magnitude)
- Weather statistics by site
- Time allocation constraints
- Stellar variability assumptions

**Outputs**: Histograms of detection SNR achieved for each architecture

**Finding**: Multiple viable pathways exist; further validation needed on assumptions

### Section 5: Architecture Assessment
**Kepner-Tregoe Decision Framework**:
- Formulated decision statement: select architecture most likely to enable Earth-analog survey
- Agreed consensus evaluation criteria and weightings
- Documented trade-offs and risks for each option
- Systematic scoring across technical/scientific/logistical domains

**Cost Model Details**:
- Bottom-up approach: telescopes → spectrographs → auxiliary → operations → personnel
- Simplified assumptions (e.g., cost proportional to aperture)
- Range: ~$336M to $837M total program cost
- Significant cost drivers: telescope construction, spectrograph development, operations

**Risk Analysis**:
- Stellar variability mitigation (high consequence, high likelihood)
- Personnel retention and expertise availability (high consequence, medium likelihood)
- Technology maturity (medium consequence, varying likelihood by architecture)
- Schedule uncertainty (high consequence, medium likelihood)
- Observing cadence/time availability (medium consequence, high likelihood)

### Section 6: EPRV Roadmap
**Three-Stage Implementation (15 years)**:

**Stage 1 (5 years, ~2020-2025)**: Assessment & Mitigation R&A
- Stellar variability characterization and mitigation validation
- Instrument technology development and prototype testing
- Precursor survey planning and target list management
- EPRV Working Group continuation with advisory function

**Stage 2 (5-10 years, ~2025-2030)**: Precursor Survey & R&D
- Execute surveys on green star list using current-generation EPRV instruments
- Demonstrate feasibility and survey methodologies
- Validate assumptions on stellar variability correction
- Parallel R&D for improved instrument capabilities
- Technology testing beds with full end-to-end systems

**Stage 3 (5-10 years, ~2030-2035+)**: Full EPRV Survey
- Deploy improved instruments with enhanced precision
- Execute habitablezone Earth-analog survey
- Continued technology maturation

**Gateway Reviews**: 2-5 year intervals assessing progress toward stage goals; potential off-ramps if assumptions fail

**Critical Investments Recommended**:
1. **Dedicated R&A program**: Long-term, large-scale interdisciplinary research addressing stellar physics and RV methods
2. **Personnel development**: 4-5 year postdoctoral fellowships in high-precision RV and stellar/solar physics
3. **Research Coordination Network**: Standing advisory committee for inter-instrument coordination
4. **Data infrastructure**: Centralized RV dataset repository and open-source analysis pipeline
5. **Knowledge leveraging**: Coordinate existing instruments (HARPS, ESPRESSO, NEID, etc.) for systematic studies
6. **Technology testbeds**: Full end-to-end systems coupled to solar feeds for concept validation
7. **Telluric spectroscopy**: Extensive lab studies using CRDS and high-intensity light sources
8. **Collaborative framework**: Domestic and international partnerships for resource sharing

### Section 7: Conclusions
**Primary Findings**:
1. Multiple viable architectures exist for Earth-analog EPRV survey
2. Stellar variability mitigation is the critical technical risk; precision requirement: ~10 cm/s on timescales of observation campaigns
3. Personnel expertise retention crucial; current career structure insufficient
4. Dedicated R&A program essential for sustained progress
5. Knowledge transfer from current instruments critical
6. Data pipeline and analysis tool gaps must be addressed
7. Technology development critical for next-generation capabilities
8. Program cost comparable to MIDEX-class space mission

**Recommendation**: Adopt 15-year roadmap with three-stage approach, starting with Stage 1 feasibility assessment, contingent on demonstrating stellar variability mitigation feasibility.

---

## Summary Table

| Element | Key Point |
|---------|-----------|
| **Core Challenge** | Stellar variability ~10× required RV precision; mitigation unproven |
| **Best Architecture** | Hybrid approach (Architecture VIIIa) balancing cost, risk, and capability |
| **Timeline** | 15-year phased program (5+5+5 years) with gateway reviews |
| **Cost** | $336M-$837M total (comparable to MIDEX mission) |
| **Highest Risk** | Personnel expertise retention and stellar variability mitigation |
| **Lowest Risk** | Building on existing facilities with new technology |
| **Required Inputs** | R&A funding, personnel pipeline, international collaboration |
| **Success Probability** | Dependent on stellar variability assumptions validation |

---

*Summary prepared for mobile reading. See original PDF for complete tables, detailed cost breakdowns (Appendix C), full risk matrix (Appendix D), and analysis group reports (Appendix A).*
