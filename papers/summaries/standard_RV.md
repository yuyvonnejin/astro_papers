# Radial Velocities as an Exoplanet Discovery Method

**Authors**: Jason T. Wright
**Year**: 2017
**Journal/Source**: arXiv:1707.07983v2 [astro-ph.EP]
**Pages**: 13
**PDF**: papers/standard_RV.pdf

## What This Paper Does

This is a review chapter that provides a comprehensive introduction to the precise radial velocity (RV) technique for exoplanet detection. It covers the physical basis of the method (Doppler shifts from stellar reflex motion), the two primary instrumental approaches (stable spectrographs and absorption cells), and the major challenges posed by stellar "jitter" -- spurious Doppler signals from magnetic activity, granulation, and oscillations. It also discusses target selection, optical vs. infrared observations, and future directions toward detecting Earth analogs.

## Key Methods and Techniques

- **Radial velocity mass function**: Derives planet minimum mass (M*sin(i)) from the semi-amplitude K, period P, and eccentricity e of the stellar reflex motion
- **Stable spectrograph method**: Fiber-fed, vacuum-enclosed, temperature-controlled spectrographs with emission-line calibration (ThAr lamps or laser frequency combs). State of the art: HARPS (<1 m/s), ESPRESSO (targeting 10 cm/s)
- **Absorption cell method**: Gas cell (iodine I2 or HF) placed in the starlight path; imprints reference features that track all instrumental shifts. Achieved ~3 m/s precision (Butler et al 1996). Responsible for most early exoplanet discoveries
- **Barycentric correction**: Subtracting Earth's rotation (~300 m/s) and orbital motion (~30 km/s) using JPL ephemerides; correction is 4-5 orders of magnitude larger than planetary signals
- **Differential radial velocities**: Measuring changes in redshift between epochs rather than absolute values; systematic errors cancel, achieving >100x better precision than absolute RV (~100 m/s)
- **Jitter mitigation strategies**:
  - Activity indicators (CaII H&K, H-alpha emission) to correlate with RV variations
  - Line bisector span (BIS) analysis to detect non-Doppler line shape changes
  - Wavelength-dependent RV analysis (spurious signals vary with wavelength; true motion does not)
  - Avoidance: targeting quiet, old, slowly-rotating G/K dwarfs

## Main Results

- First strong exoplanet detections were hot Jupiters: 51 Peg b (K ~ 60 m/s, P = 4.2 days; Mayor & Queloz 1995)
- Jupiter induces 12 m/s motion on the Sun; Earth induces only 9 cm/s (currently undetectable)
- Detection sensitivity is strongest around lowest-mass stars (favorable mass ratio)
- Best RV targets are bright, old, cool dwarf stars with rich narrow absorption lines and low activity
- Infrared RV is essential for late-M dwarfs; habitable-zone precision requirements are ~10x less stringent for these stars
- Stellar jitter is the dominant barrier below ~1 m/s precision, especially from magnetic activity and granulation

## Key Equations and Formulas

- **Mass function** (Eq. 1): Relates observable K, P, e to the unseen companion mass, seen star mass, and orbital inclination. The fundamental equation of spectroscopic binary analysis
- **Exoplanet approximation** (Eq. 2): Simplified mass function for large star-to-planet mass ratio; K scales as M_planet*sin(i) * P^(-1/3) * M_star^(-2/3)
- **Scaling relations** (Eqs. 3-6): K ~ 28 m/s for a Jupiter at 1 yr around a solar-mass star; K ~ 0.09 m/s for an Earth at 1 yr around a solar-mass star
- **Relativistic Doppler formula** (Eq. 7): z = (lambda_obs - lambda_rest) / lambda_rest, relating observed wavelength shift to relative radial velocity

## Limitations and Caveats

- RV only measures M*sin(i), not the true planet mass (inclination degeneracy)
- Stellar jitter sets a floor on detection sensitivity that is difficult to overcome, particularly for young, active, or evolved stars
- Absorption cell spectroscopy does not easily support line-shape diagnostics (BIS analysis)
- Optical RV is limited for very cool M dwarfs (insufficient optical flux); IR instruments are needed but face greater calibration challenges
- False positive detections from stellar activity masquerading as planetary signals remain a persistent problem (e.g., Gliese 581 HZ planets: Robertson et al 2014)

## Connections to Other Work

- **Juliet_transit_2019.pdf**: Juliet is a Bayesian framework that jointly models RV and transit data; this review provides the RV theory that Juliet builds upon
- **Latest_RV.pdf / statistical_RV.pdf**: Likely cover more recent developments in RV analysis methods referenced here as future directions
- **HD20794d.pdf / kepler-22b.pdf / TIC139270665.pdf**: Specific planet discoveries/confirmations that use RV methods described in this review
- **BoxFitting.pdf / transit_and_occulations.pdf**: Transit detection methods that are complementary to RV (RV provides mass; transits provide radius)
- **Lomb-Scargle-Periodogram_2017.pdf**: Periodogram analysis is a key tool for identifying periodic RV signals and distinguishing them from activity

## Open Questions / Future Work

- Can instrumental precision reach 1 cm/s (e.g., CODEX) to detect Earth analogs?
- Can stellar jitter be modeled and subtracted well enough to reveal 9 cm/s Earth-like signals?
- How do planet occurrence rates depend on stellar mass across the full M-K-G-F range?
- Can near-IR RV instruments (HPF, CARMENES) achieve competitive precision for M-dwarf surveys?
- How to reliably distinguish activity-induced signals from genuine low-amplitude planets in cases where periods overlap with stellar rotation?

## Relevance to RV/Transit Research

This is a foundational reference for understanding the RV method. It establishes the theoretical framework (mass function, scaling relations), explains the two major instrumental approaches, and catalogues the sources of systematic error (jitter) that any RV analysis pipeline must address. It directly informs the interpretation of results from tools like Juliet and is essential context for any paper reporting RV-based planet detections or mass measurements in the collection.

## Detailed Section Notes

### Pages 1-3: Abstract, Introduction, Binary Systems, Redshift Measurements

- **Core topic**: Review of the precise radial velocity (RV) technique as a cornerstone of exoplanet discovery
- **Author**: Jason T. Wright, Penn State (Department of Astronomy & Astrophysics, Center for Exoplanets and Habitable Worlds)
- **Abstract summary**: RV method measures Doppler shifts in stellar spectral features to track line-of-sight gravitational accelerations caused by orbiting planets. Roots in binary star astronomy. Requires control of telescope motion, instrument calibration, and spurious Doppler shifts ("jitter"). Two calibration methods: stable spectrograph and absorption cell. Jitter sources include stellar magnetic activity and photospheric motions/granulation.
- **Radial velocities in astronomy**: Most astronomical knowledge comes from photons. Radial velocities (line-of-sight motions) measurable with great precision via Doppler shift, while transverse motions often imperceptible.
- **Binary systems and the mass function**:
  - Equation 1: The mass function f = PK^3(1-e^2)^(3/2) / (2piG) = M_unseen^3 sin^3(i) / (M_unseen + M_seen)^2
  - Parameters: K = RV semi-amplitude, P = period, e = eccentricity, i = inclination, T0 = phase, omega = argument of periastron, gamma = systemic velocity
  - Equation 2: Simplified for exoplanets (large mass ratio limit): K ~ (2piG / PM*^2)^(1/3) * M_planet*sin(i) / sqrt(1-e^2)
- **Key scaling relations** (Equations 3-6):
  - Jupiter at 1 yr orbit around solar-mass star: K ~ 28 m/s
  - Hot Jupiter (short period): much larger K (51 Peg b = 60 m/s)
  - Earth around Sun: only ~9 cm/s (currently undetectable)
  - Detection most sensitive around lowest-mass stars
- **Historical context**: First strong detections were Jovian planets in short-period orbits (Latham et al 1989; Mayor & Queloz 1995)
- **Redshift measurements**: Starlight imprinted with absorption lines; rest wavelengths known from atomic physics; radial motion causes Doppler shifts

### Pages 4-10: Redshifts, Barycentric Motion, Measurement Methods, Jitter, Target Selection

- **Absolute vs differential RV** (p4):
  - Absolute RV: measured against lab rest wavelengths; accuracy ~100 m/s (limited by wavelength calibration)
  - Differential RV: measures *change* in redshift between epochs; >100x more precise because systematic errors cancel
  - Equation 7: Relativistic Doppler formula z = (lambda_obs - lambda_rest)/lambda_rest
- **Barycentric correction** (p4-5):
  - Earth rotates at ~300 m/s, orbits Sun at ~30 km/s -- these motions must be subtracted
  - Barycentric correction can be 4-5 orders of magnitude larger than the planetary signal
  - Problem is not measuring tiny redshifts, but measuring modest redshifts to 1 part in 10^4 or better
  - JPL ephemerides used; International Earth Rotation Service provides orientation data
  - Detailed procedure in Wright & Eastman (2014)
- **Spectrograph resolution**: R = lambda/delta_lambda ~ 50,000-100,000; one pixel ~ 1 km/s; giant planets require ~10^-2 pixel precision; Earth-mass planets require 10^-4 to 10^-5 pixel precision (~fraction of a nanometer on detector)
- **Stable spectrograph method** (p6):
  - Remove spectrograph from telescope (minimize flexure); couple via optical fiber (scramble starlight)
  - Track remaining variations with emission lamp (e.g., thorium-argon) or laser frequency combs locked to atomic clocks
  - First strong detection: Latham et al (1989)
  - State of the art: HARPS (<1 m/s), ESPRESSO (aspires to 10 cm/s)
  - Modern instruments use cryostats and vacuum chambers for exquisite temperature/pressure control
- **Absorption cell method** (p6):
  - Gas cell (HF or iodine I2) placed in starlight path; imprints reference absorption features
  - Features follow same optical path as starlight, tracking all instrumental shifts
  - Campbell & Walker (1979): HF gas, ~10 m/s precision
  - Marcy & Butler (1992): molecular iodine; Butler et al (1996): ~3 m/s through modeling of iodine spectrum and line spread function
  - Many spectrographs retrofitted with absorption cells for 1-10 m/s precision
- **Radial velocity jitter** (p7-9):
  - Spurious Doppler signals from non-center-of-mass stellar motions
  - Worst for spotty, rapidly rotating, low-gravity stars
  - Sources of jitter:
    1. **Stellar magnetic activity**: Surface brightness inhomogeneities (plage, faculae, spots) break rotational symmetry of line profiles. Worse for young, fast-rotating stars. Stars spin down over time, weakening dynamo and jitter.
    2. **Photospheric motions / granulation**: Convective cells with hot rising material create net blueshift. Stochastic creation/destruction of granules makes profile time-variable. Amplitude ~m/s, decreases with increasing surface gravity.
    3. **Global oscillations**: p-mode oscillations (5-minute period); RV variations on minutes-to-hours timescales, ~1 m/s amplitude.
- **Jitter identification and mitigation** (p8-10):
  - **Avoidance**: Target bright, unevolved, old, late-G and K dwarfs (intrinsic variations ~1 m/s)
  - **Activity indicators**: Emission in cores of deep lines (CaII H&K, NaI D, H-alpha) correlates with magnetic activity. Rotationally modulated spots: Doppler signature out of phase with activity by pi/2. Activity cycles: simple correlation (stronger field = more redshifted lines). Failure to check can lead to spurious planet detections (Wright et al 2008; Robertson et al 2014).
  - **Line shape analysis**: Line bisector traces center of line as function of depth. Bisector span (BIS) = difference in bisector position near top vs bottom. Correlations between RV and BIS are red flags for non-planetary signals. Easier in stable spectrographs; not routine in absorption cell spectroscopy.
  - **Wavelength dependence**: True motion shifts all wavelengths equally; spurious effects (e.g., spot-induced) are wavelength-dependent (less pronounced in IR). More tractable in stable spectrograph work.
- **Target selection** (p10):
  - Best targets: bright, old, dwarf, cool stars with rich, narrow absorption features
  - Avoid: hot stars (few features), fast rotators (vsini > 10 km/s), young stars (active, fast), giant stars (atmospheric variability)
  - Reasons to push outside optimal region: stellar mass dependence of planet occurrence, mass measurements of transiting planets (Kepler, K2)

### Pages 11-13: Optical vs IR, Future Challenges, References

- **Optical vs infrared RV** (p11):
  - Optical preferred: better calibrated absorption cells, better-behaved detectors, less telluric contamination
  - IR motivation: optimizing sensitivity to habitable-zone planets around late-M dwarfs. These stars have close-in HZs (shorter periods), favorable mass ratios, and emit mostly in near-IR.
  - Precision requirement for HZ planets around M dwarfs is ~10x less stringent than around G/K dwarfs
  - New NIR instruments: Habitable Zone Planet Finder (HPF), CARMENES (stable spectrographs); also gas cell work (Bean et al 2010; Gao et al 2016)
- **Future challenges and opportunities** (p11):
  - RV will remain a cornerstone: needed to confirm transit discoveries, rule out false positives, measure masses
  - Jupiter analogs require decades of observation; archival RVs remain relevant
  - Push toward detecting Earth analogs: requires detecting 9 cm/s signal
  - Most ambitious plans: 1 cm/s stability (e.g., CODEX), with sufficient collecting area to avoid photon-noise limits
  - Two frontiers: instrumental precision AND stellar jitter understanding/mitigation
- **References** (p11-13): ~35 references spanning 1979-2016, covering foundational RV work, instrumentation, jitter studies, and planet detections
