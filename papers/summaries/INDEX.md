# Paper Collection Index
**Generated**: 2026-02-20
**Total**: 29 papers

## Topic Clusters

### Exoplanet Detection -- Radial Velocity
| File | Title | Year | One-liner |
|------|-------|------|-----------|
| standard_RV.md | Radial Velocities as an Exoplanet Discovery Method | 2017 | Comprehensive review of RV technique: Doppler shifts, stable spectrographs, jitter mitigation strategies |
| statistical_RV.md | Exoplanet Detection with Radial Velocities: A Review of Statistical Methods | 2023 | Review of RV analysis pipeline: spectral reduction, nuisance signals, statistical detection methods |
| HD20794d.md | The HARPS Search for Earth-like Planets in the Habitable Zone | 2011 | HARPS RV survey of 10 bright stars: discovery of super-Earths and Neptune-mass planets |
| Latest_RV.md | Extreme Precision Radial Velocity Working Group Final Report | 2021 | 15-year roadmap for EPRV technology to detect Earth analogs via RV to ~10 cm/s precision |

### Exoplanet Detection -- Transit Methods
| File | Title | Year | One-liner |
|------|-------|------|-----------|
| BoxFitting.md | A Box-Fitting Algorithm for Detecting Periodic Transits | 2002 | Box Least Squares (BLS) transit detection algorithm optimized for computational efficiency |
| Btalha_Planetary_candidates_2012.md | Planetary Candidates Observed by Kepler III: Analysis of First 16 Months | 2012 | 1091 new Kepler planet candidates with transit detection pipeline and stellar characterization |
| Juliet_transit_2019.md | JULIET: A Versatile Modeling Framework for Transiting Exoplanetary Systems | 2019 | Open-source nested sampling toolkit for joint transit+RV+photometry analysis with Bayesian inference |
| Robnik_newtransit_pipeline_2026.md | Exoplanet Transit Search at Detection Limit: Detection and False Alarm Vetting Pipeline | 2026 | Statistical pipeline for detecting small planets at Kepler noise limit with false positive vetting |
| transit_and_occulations.md | Transits and Occultations | 2009 | Technical review of transit/occultation methods: photometry, spectroscopy, Rossiter-McLaughlin effect |
| kepler-22b.md | Characteristics and Validation of Habitable-Zone Super-Earth Kepler-22b | 2011 | Discovery of first confirmed habitable-zone exoplanet using transit+RV+asteroseismic validation |
| TIC139270665.md | Discovery and Characterization of TIC 139270665 b: A Warm Sub-Saturn Exoplanet | 2024 | TESS detection and characterization combining photometry, spectroscopy, and RV measurements |
| exoMiner+2026.md | ExoMiner++ 2.0: Deep Learning for Exoplanet Discovery in TESS Full-Frame Images | 2026 | CNN approach for transit detection in TESS FFI data directly from 2D pixel-level data |

### Stellar Characterization & Gaia
| File | Title | Year | One-liner |
|------|-------|------|-----------|
| Andrae_GaiaDR3spectra_2022.md | Gaia DR3 Spectral Parameters: Determining Stellar Properties from Gaia Spectra | 2023 | Bayesian MCMC framework deriving Teff, logg, metallicity from Gaia DR3 spectroscopy for millions of stars |
| Casagrande_EffT_InfraRed_Galah_2021.md | Effective Temperature of Infrared-Bright Stars in the GALAH Survey | 2021 | Infrared flux method for determining stellar temperatures in GALAH spectroscopic survey |
| Casagrande_Gaia_table_bolometric_corrections_2018.md | On the Use of Gaia Magnitudes and New Tables of Bolometric Corrections | 2018 | Gaia photometric calibrations and bolometric corrections for stellar parameter determination |
| Mucciarelli_StellarT_GaiaEDR3_2021.md | Deriving Stellar Effective Temperatures from Gaia EDR3 Photometry | 2021 | Color-temperature calibrations for deriving Teff from Gaia EDR3 photometry without spectroscopy |
| Thompson_StarStatsCatalogue_2018.md | Kepler Object of Interest (KOI) Catalog: Stellar Properties Data Release 25 | 2018 | KOI catalog characterizing ~8000 planet candidates with stellar properties and reliability metrics |
| distance_from_parallaxes.md | Estimating Distances from Parallaxes | 2015 | Tutorial on Bayesian inference for converting parallax measurements to stellar distances |
| expo_atmosphere.md | Exoplanet Atmospheres | 2010 | Comprehensive review of exoplanet atmospheric characterization methods and observations |

### Cosmology & Fundamental Physics
| File | Title | Year | One-liner |
|------|-------|------|-----------|
| Planck Cosmological Parameters.md | Planck 2018 Results. VI. Cosmological Parameters | 2018 | Final Planck mission CMB constraints on Lambda-CDM parameters: H₀, Ωₘ, Ωₑ, τ with unprecedented precision |
| Riess_LocalValHubbleConstant_2022.md | A Comprehensive Measurement of H₀ from SHOES | 2022 | SH0ES Cepheid+SNe Ia distance ladder yielding H₀=73.04±1.04 (5σ tension with Planck) |
| earlyUniverseobservations.md | JWST Early Universe Observations and ACDM Cosmology | 2023 | Tests alternative cosmology models (CCC+TL, ACDM+TL) against JWST high-redshift galaxy observations |
| Einstein_paradox.md | On the Einstein Podolsky Rosen Paradox | 1964 | Bell's theorem proving no local hidden variable theory reproduces quantum mechanics |

### Observational Facilities & Surveys
| File | Title | Year | One-liner |
|------|-------|------|-----------|
| zwicky transient facility.md | The Zwicky Transient Facility | 2019 | Wide-field time-domain survey detecting transients: supernovae, kilonovae, tidal disruption events |
| LIGO_imported.md | Observation of Gravitational Waves from a Binary Black Hole Merger | 2016 | First LIGO detection of GW150914: binary black hole merger 1.3 billion light-years away |
| M87_imported.md | First M87 Event Horizon Telescope Results: The Shadow of Supermassive Black Hole | 2019 | EHT first image of black hole shadow using VLBI at 230 GHz with ~20 microarcsecond resolution |
| multi-messenger ob neutron star merger.md | Multi-Messenger Observations of a Binary Neutron Star Merger | 2017 | GW170817: first joint gravitational wave + electromagnetic detection of neutron star merger |

### Statistical Methods & Software Tools
| File | Title | Year | One-liner |
|------|-------|------|-----------|
| Lomb-Scargle-Periodogram_2017.md | Understanding the Lomb-Scargle Periodogram | 2017 | Pedagogical treatment of Lomb-Scargle spectral analysis for unevenly-sampled time series |
| Daniel_exoplanet_gradient_based_prob_2021.md | exoplanet: Gradient-based Probabilistic Inference for Exoplanet Data | 2021 | Open-source Python toolkit for Bayesian exoplanet modeling: transits, RVs, astrometry, time-domain photometry |

## Suggested Reading Order

### Track 1: RV Methods (start here if new to radial velocity)
1. **standard_RV.md** - Foundational review of RV principles, instruments, and jitter challenges
2. **statistical_RV.md** - Build on foundations with detailed statistical analysis methods
3. **HD20794d.md** - See RV methods applied to real science with HARPS observations
4. **Latest_RV.md** - Understand future directions and extreme precision frontiers

### Track 2: Transit Methods (start here if new to transits)
1. **BoxFitting.md** - Foundational BLS detection algorithm
2. **transit_and_occulations.md** - Technical review of transit and occultation physics
3. **kepler-22b.md** - See comprehensive validation methodology on real exoplanet discovery
4. **Btalha_Planetary_candidates_2012.md** - Scale up to pipeline detecting 1000+ candidates
5. **Robnik_newtransit_pipeline_2026.md** - Modern statistical approaches at detection limits
6. **exoMiner+2026.md** - Deep learning approaches on full-frame imaging

### Track 3: Stellar Parameters (supporting knowledge for both RV & transit)
1. **distance_from_parallaxes.md** - Essential Bayesian tutorial for Gaia parallax distances
2. **Casagrande_Gaia_table_bolometric_corrections_2018.md** - Gaia photometry and bolometric corrections
3. **Mucciarelli_StellarT_GaiaEDR3_2021.md** - Derive stellar temperatures from Gaia colors
4. **Andrae_GaiaDR3spectra_2022.md** - Most complete stellar characterization from Gaia spectra
5. **Thompson_StarStatsCatalogue_2018.md** - Large-scale characterization and reliability metrics

### Track 4: Tools & Methods (use as reference during analysis)
1. **Lomb-Scargle-Periodogram_2017.md** - Essential for period detection in unevenly-sampled data
2. **Daniel_exoplanet_gradient_based_prob_2021.md** - Modern Bayesian toolkit description
3. **Juliet_transit_2019.md** - Comprehensive transit+RV modeling framework

### Track 5: Cosmology & Big Picture (context for exoplanet science)
1. **Planck Cosmological Parameters.md** - Current cosmological model from CMB observations
2. **Riess_LocalValHubbleConstant_2022.md** - Tension with CMB measurements; Hubble tension problem
3. **earlyUniverseobservations.md** - Alternative cosmological models from JWST observations

### Track 6: Observational Breakthroughs (inspiring applications)
1. **LIGO_imported.md** - First gravitational wave detection (2015)
2. **M87_imported.md** - First black hole image (2019)
3. **multi-messenger ob neutron star merger.md** - Multi-messenger astronomy with GW170817
4. **zwicky transient facility.md** - Modern time-domain survey architecture

### Track 7: Applied Case Studies (see methods in action)
- **expo_atmosphere.md** - Exoplanet atmospheric physics and observations
- **TIC139270665.md** - Recent discovery paper demonstrating modern characterization workflow

## Key Cross-Paper Connections

### Exoplanet Detection Methods (RV ↔ Transit Integration)
- **standard_RV.md** + **BoxFitting.md**: Complementary planet detection techniques, often used together
- **Juliet_transit_2019.md** explicitly combines both RV and transit data in single framework
- **kepler-22b.md** demonstrates integration of transits + RVs + asteroseismology for validation
- **TIC139270665.md** uses modern joint TESS photometry + ground-based RV strategy

### Stellar Characterization Pipeline
- **distance_from_parallaxes.md** → **Casagrande_Gaia_table_bolometric_corrections_2018.md**: Gaia parallax distances feed into bolometric corrections
- **Casagrande_Gaia_table_bolometric_corrections_2018.md** → **Andrae_GaiaDR3spectra_2022.md**: Multi-wavelength approach to derive complete stellar parameters
- **Mucciarelli_StellarT_GaiaEDR3_2021.md** provides photometric alternative when spectra unavailable
- **Thompson_StarStatsCatalogue_2018.md** builds on Kepler stellar characterization and reliability assessment

### Exoplanet Characterization Methods
- **transit_and_occulations.md** → **expo_atmosphere.md**: Transits enable atmosphere characterization through spectroscopy
- **Btalha_Planetary_candidates_2012.md** uses BLS algorithm from **BoxFitting.md** for detection
- **Robnik_newtransit_pipeline_2026.md** modernizes detection at noise limit via Bayesian methods
- **exoMiner+2026.md** represents machine learning alternative to traditional BLS for FFI data

### Statistical & Computational Methods (Cross-cutting)
- **Lomb-Scargle-Periodogram_2017.md**: Fundamental period-finding tool used across RV and transit analysis
- **Daniel_exoplanet_gradient_based_prob_2021.md** (exoplanet toolkit): Implements methods from **statistical_RV.md** and **Juliet_transit_2019.md**
- **Robnik_newtransit_pipeline_2026.md** applies Bayesian statistical framework to transit vetting

### Observational Facilities & Data Quality
- **zwicky transient facility.md** demonstrates survey strategy for transient discovery
- **Thompson_StarStatsCatalogue_2018.md** provides Kepler data reliability and completeness assessment
- **Latest_RV.md** discusses facility requirements (telescopes/spectrographs) for EPRV surveys

### Cosmological Context
- **Planck Cosmological Parameters.md** (CMB-based H₀) vs. **Riess_LocalValHubbleConstant_2022.md** (distance ladder): Hubble tension motivates alternative models in **earlyUniverseobservations.md**
- **Einstein_paradox.md** provides foundational quantum mechanics context for fundamental physics discussions

### Major Observatories & Breakthroughs
- **LIGO_imported.md** (gravitational waves) + **M87_imported.md** (black hole imaging) + **multi-messenger ob neutron star merger.md**: Three landmark detections opening new observational windows
- **zwicky transient facility.md** provides systematic framework for discovering such transients

