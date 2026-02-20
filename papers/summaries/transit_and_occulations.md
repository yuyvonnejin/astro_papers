# Transits and Occultations

**Authors**: Joshua N. Winn (MIT) | **Year**: ~2009 | **Journal/Source**: Exoplanet Handbook Chapter | **Pages**: 25 pages | **PDF**: papers/transit_and_occulations.pdf

---

## What This Paper Does

Comprehensive technical review of transit and occultation methods for characterizing exoplanets. Covers detection techniques, physical measurements (planet radius, mass, atmospheric properties), observational strategies, and future prospects with space missions like Kepler. Serves as foundational reference for transit photometry and spectroscopy methodology.

---

## Key Methods and Techniques

**Transit Photometry**: Measures brightness dips as planet passes in front of star; reveals planet radius, orbital parameters, and atmospheric presence.

**Occultation Spectroscopy**: Observes star-planet configuration to measure thermal emission; determines atmospheric composition and temperature.

**Rossiter-McLaughlin Effect**: Detects anomalous Doppler shift during transit due to planet obscuring rotating stellar disk; reveals planetary orbital alignment relative to stellar spin.

**Radial Velocity Monitoring**: Combined with transit timing, determines planetary masses through gravitational interactions.

**Multi-wavelength Analysis**: Transit depth varies with wavelength (atmospheric opacity); allows detection of atmospheric species (water, methane, clouds).

**Timing Variations**: Deviations in transit timing reveal gravitational perturbations from additional planets in system.

---

## Main Results

**Planetary Characterization Capabilities**:
- Precise planet radii from transit depths
- Planet masses from RV/transit combinations
- Orbital eccentricities from transit timing
- Atmospheric composition from spectroscopy
- Spin-orbit alignment angles via Rossiter-McLaughlin

**Observable Examples**:
- HD 189733b: Water detection at 1.6 μm and methane features
- HD 209458b: Hydrogen exosphere, extended atmosphere
- HD 147506b: Clear detection of water vapor
- XO-3b: Highly misaligned system (>30°)

**Key Findings**:
- Most transiting planets show large orbital periods but eccentric orbits; tidal circularization timescales exceed stellar ages
- Close-in giant planets may exhibit tide-driven orbital decay
- Many systems show significant spin-orbit misalignment, suggesting dynamical planet migration
- Atmospheric characterization reveals diversity: clear atmospheres, dust, clouds, molecular species

---

## Key Equations and Formulas

**Transit Depth** (planet/star radius ratio):
δ = (Rp/R*)²

**Impact Parameter** (relative orbital geometry):
b = a cos(i) / R* (where i is inclination, a is semi-major axis)

**Duration of Transit**:
T ≈ (2R*/v) √(1 - b²)

**Rossiter-McLaughlin Shift** (projected spin-orbit angle):
Δλ ∝ v sin(i*) × sin(λ) (where λ is projected angle)

**Occultation Flux** (thermal emission):
Fp = Rp² × Teff / (d × R*)²

**Radial Velocity Amplitude** (from Kepler's laws):
K = (2π G M sin(i)) / (P (M + M*)^(2/3))

---

## Limitations and Caveats

**Observational Challenges**:
- Geometric constraint: requires near-edge-on alignment (i > 85°); misses many systems
- Limited to relatively close planets; long-period planets rarely transit
- Small signal requires high precision photometry (parts per 10,000)
- Stellar activity and noise can mask or mimic transit signals

**Atmospheric Analysis Limitations**:
- High atmospheric clouds/haze can mask molecular features
- Grazing transits give lower precision measurements
- Degeneracies between atmospheric parameters (composition, temperature, cloud properties)
- Small planets and faint stars remain challenging

**Physical Interpretation Issues**:
- Transit timing variations require multiple planets; degeneracies in multi-planet orbital solutions
- Tidal circularization timescales highly uncertain; complex histories possible
- Spin-orbit misalignment interpretation debated: possible causes include dynamical interactions, stellar binary companion influence, or primordial disk warping
- Orbital precession can complicate long-term trend measurements

**Stellar Effects**:
- Stellar activity (starspots, convection) introduces noise
- Limb darkening uncertainties affect measured parameters
- Stellar rotation can complicate Rossiter-McLaughlin signal interpretation

---

## Connections to Other Work

**Radial Velocity Methods**: Transit mass combined with RV amplitude determines true mass (breaks M sin i degeneracy). RV helps identify additional planets perturbing transit timing.

**Direct Imaging**: Complements transits for young, hot planets; transits probe older, cooler systems.

**Astrometry**: Parallax measurements provide absolute stellar distances; improve model fitting for transiting systems.

**Binary Star Eclipses**: Classical eclipse timing methods (Sterne 1940; Kallirath & Milone 2009) underpin modern exoplanet transit analysis.

**Planet Formation Theory**: Transit observations of atmospheric composition inform migration mechanisms and disk-planet interactions.

**Stellar Rotation Models**: Understanding stellar spin-orbit alignment connects to angular momentum conservation in protoplanetary disks.

---

## Open Questions / Future Work

**Atmospheric Characterization**:
- Can we detect biosignatures (O₂, O₃) in habitable zone transiting planets?
- How do atmospheric escape rates affect planetary evolution?
- What drives formation of extended exospheres (e.g., hydrogen haloes)?

**System Architecture**:
- Why such diversity in spin-orbit alignment? Multiple migration pathways?
- Do all close-in planets undergo tidal decay, or are long-term stable orbits possible?
- Can transits reliably detect exomoons or rings?

**Multi-Planet Systems**:
- Can transit timing variations detect Earth-mass planets around Sun-like stars?
- How many habitable exoearths exist in transiting systems?

**Mission Prospects**:
- Kepler will survey 10⁵ stars (3-4 year mission); expected hundreds of Earth-size planets
- Secondary eclipses in visible light (not just infrared) enable dayside temperature measurements
- James Webb Space Telescope will push atmosphere studies to smaller planets
- Ground-based surveys (SuperWASP, CoRoT) target bright stars for follow-up

---

## Relevance to RV/Transit Research

**Direct Applications**:
- Transit method complements RV by measuring true planetary masses (M sin i → M)
- Combined RV+transit provides complete orbital solution: eccentricity, longitude of periastron, system inclination
- Transit timing variations can detect sub-Earth-mass perturbers missed by RV

**Practical Synergies**:
- RV identifies candidate planets; transit follow-up confirms and characterizes
- RV measures stellar rotation period; Rossiter-McLaughlin requires this for interpretation
- Joint modeling of RV and transit light curves improves parameter precision

**Population Context**:
- Transit surveys (Kepler) discovering many low-mass planets in short orbits, complementing RV's preference for massive planets
- Transiting systems enable atmospheric spectroscopy; RV systems typically lack this capability
- Future missions will find habitable-zone planets via transits; RV surveys probe different orbital regions

---

## Detailed Section Notes

### Section 1-2: Motivation & Historical Context
- Eclipsing binary star methods (Russell 1948; Sterne 1940) established mathematical framework
- First exoplanet transit: HD 209458b (Charbonneau et al. 2000)
- Advantages over RV: direct radius measurement, atmospheric access, true mass determination
- Geometric limitation: only ~10% of random systems have favorable alignment

### Section 3: Transit Photometry Fundamentals
- Light curve shape contains geometry and physics
- Impact parameter b controls ingress/egress duration and depth
- Limb darkening complicates but enables stellar characterization
- Rossiter-McLaughlin anomaly during transit reveals spin-orbit angle λ
- Expected signal: ΔF/F ~ 10⁻³ for Jupiter, 10⁻⁴ for Earth (requires space-based precision)

### Section 4: Transit Spectroscopy
- Wavelength-dependent transit depths reveal atmospheric opacity
- Rayleigh scattering dominates UV/blue (explains haze/clouds)
- Molecular features (H₂O, CH₄, CO₂) detected at infrared wavelengths
- Examples: HD 189733b (water; Hubble), HD 209458b (hydrogen exosphere; HST)
- Degeneracies: cloud altitude/opacity, temperature, composition

### Section 5: Occultation Spectroscopy (Secondary Eclipses)
- Measures thermal emission during planet-star conjunction
- Directly determines dayside temperature
- Atmospheric composition via reflected light less commonly observed
- Can detect occulted hot companions (brown dwarfs, close stellar binaries)
- Constraints on heat transport (day-night temperature differences)

### Section 6: Orbital Dynamics & Rossiter-McLaughlin
- Projected spin-orbit angle λ measures misalignment
- Hot Jupiters show surprising range: some retrograde (λ > 90°), some polar
- Tidal spin-orbit alignment predicted but ~20-30 clear misaligned systems
- Explanations: planet-planet scattering, stellar-binary perturbations, primordial disk warping
- Timescales: stellar age < tidal alignment timescale suggests dynamical origin

### Section 7: Timing Variations & Additional Planets
- Transit timing variations (TTV) probe orbital perturbations
- Detectable for planets with masses > Earth; sensitive to resonances
- Degeneracies in multi-planet solutions; require long observation spans
- Example: HAT-P-7, XO-3 systems show non-zero eccentricities (evidence of past interactions)

### Section 8: Tidal Effects
- Close-in planets experience tidal heating; affects radius, atmospheric structure, evolution
- Tidal circularization timescales: for short-period planets often exceed age (implying recent arrival or eccentric orbit injection)
- Tidal synchronization: most systems show synchronized rotation (spin period = orbital period)
- Heat-generated atmospheric expansion may explain inflated radii of some hot Jupiters

### Section 9: Atmospheric Dynamics & Characterization
- Transmission spectroscopy probes extended atmosphere during ingress/egress
- Molecular absorption features measure mixing ratios
- Clouds/haze reduce spectral contrast; determine altitude and composition
- Hydrogen escape: extended exospheres detected via hydrogen Lyman-alpha
- Temperature structure inferred from molecular bands at different pressures

### Section 10: Future Prospects (Kepler Era)
- Kepler mission expected to revolutionize exoplanet census (targeting 10⁵ stars)
- Anticipated discoveries: hundreds of Earth-size, habitable-zone candidates
- Secondary eclipse photometry in visible light enabled by precision (parts in 10⁻⁴)
- Focus shift to smaller planets, direct mass estimates via TTV
- Ground-based surveys (CoRoT, SuperWASP) complement space missions for bright-star follow-up

### Section 11: Spectroscopic Capabilities
- HST/STIS and Spitzer observations of HD 189733b, HD 209458b established water signatures
- Future: JWST will enable spectroscopy of smaller, cooler planets
- Potential: detect biosignatures (O₂, O₃, CH₄) if habitable-zone transiting planets found
- Challenge: signal scales as (Rp/R*)² × (atmospheric scale height / Rp); small for Earth-size planets around Sun-like stars

### Section 12: System Characterization Examples
- **HD 189733b**: Eccentric orbit (e ≈ 0.0065); water and methane detected; dayside T ≈ 1440 K
- **HAT-P-7b**: Retrograde orbit (λ ≈ 180°); misaligned despite relatively old age
- **XO-3b**: Massive, eccentric planet (e ≈ 0.28); clear misalignment (λ ≈ 37°)
- These systems challenge formation/migration models; imply complex dynamical histories

---

## Summary Takeaways

Transit and occultation methods provide complementary access to exoplanet properties unavailable via radial velocity alone:
- **Radii & Densities**: Direct measurement from photometry
- **Atmospheric Composition**: Via transmission/emission spectroscopy
- **True Masses**: Combined RV+transit data
- **Orbital Alignments**: Rossiter-McLaughlin detects spin-orbit angles
- **System Dynamics**: Timing variations constrain additional planets

Technical precision has improved dramatically (Kepler's parts-per-million photometry). Future space missions (JWST, ground-based surveys) will extend characterization to Earth-size planets in habitable zones, with potential to detect atmospheric biosignatures. The method's geometric constraint (requires near-edge-on orbits) and limitation to nearby bright stars remain, but the information gain justifies ongoing observational effort. Integration with RV, direct imaging, and astrometry yields complete exoplanet system characterization.