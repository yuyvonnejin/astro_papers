# The Zwicky Transient Facility

**Authors**: Eric C. Bellm, et al.
**Year**: 2019
**Journal/Source**: Publications of the Astronomical Society of the Pacific (PASP), Vol. 131, No. 995
**Pages**: 18 pages (plus appendices)
**PDF**: papers/zwicky transient facility.pdf

---

## What This Paper Does

This paper presents the **Zwicky Transient Facility (ZTF)**, a new wide-field time-domain survey designed to detect and characterize transient and variable astrophysical phenomena across the sky. ZTF is a systematic survey instrument that combines rapid photometric discovery with follow-up spectroscopy to identify and characterize transients including supernovae, kilonovae, tidal disruption events, asteroids, and other explosive phenomena.

The paper describes the complete ZTF system: instrumentation, observational strategy, data processing pipeline, and initial science results from the first year of operations.

---

## Key Methods and Techniques

**Instrumentation:**
- 48-inch Samuel Oschin Telescope at Palomar Observatory
- Wide Field Camera (47 deg² field of view)
- Dual-arm spectrograph for immediate follow-up spectroscopy
- Filters: g-band (green), r-band (red), and i-band (infrared)
- Image subtraction photometry for detecting transients against variable stellar backgrounds

**Observational Strategy:**
- Systematic all-sky survey in rolling cadence pattern
- Two-pass survey design (northern and southern hemispheres)
- Typical 3-night cadence across survey area
- Integration times optimized for magnitude limits (ZTF g-band ~20.5 mag, r-band ~20 mag)
- Real-time alert stream for community follow-up

**Data Processing:**
- Immediate image subtraction pipeline
- Automated source detection and photometry
- Astrometric calibration using Gaia reference frame
- Real-time transient detection and public alert distribution
- Spectroscopic follow-up with automated decision making

**Analysis Techniques:**
- Host galaxy subtraction using reference images
- Multi-wavelength photometry (optical, UV, infrared)
- Spectroscopic classification from multiple facilities
- Light curve modeling and analysis
- Variability characterization

---

## Main Results

**Survey Performance:**
- Successfully detects transients down to magnitude ~20 mag
- Achieves depth of 20.5 mag (g) and 20 mag (r) in optimal conditions
- Real-time alert production with <30-minute latency from observation to public distribution
- Typical limiting magnitude varies with observing conditions (18-21 mag)

**Early Discoveries:**
- Hundreds of supernovae discovered and spectroscopically classified
- Detection of kilonovae from neutron star mergers
- Identification of tidal disruption events
- Asteroid discoveries and characterization
- Variable stars and other time-domain phenomena

**Alert Rate:**
- Produces ~1,000 transient alerts per night at discovery threshold
- Filtered community alert stream reduces false positives
- High-quality spectroscopy enables rapid classification

**Data Products:**
- Public photometric and spectroscopic databases
- Real-time alert distribution to global community
- Light curves and archival data
- Systematic follow-up observations

---

## Key Equations and Formulas

**Photometric Sensitivity:**
The limiting magnitude varies with atmospheric conditions and follows standard photometric principles:

m_limit = m_ref + 2.5 log₁₀(SNR_target / SNR_ref)

**Image Subtraction Technique:**
Detects transients by subtracting reference images:
D(x,y) = Image(x,y) - k × Reference(x,y)

where k accounts for flux scaling and PSF differences

**Astrometric Precision:**
Typical astrometric accuracy: ~0.15 arcsecond RMS
Calibrated against Gaia DR2 reference catalog

**Flux Calibration:**
Photometry calibrated using spectrophotometric standard stars observed nightly, with absolute calibration tied to Sloan Digital Sky Survey (SDSS) photometry

---

## Limitations and Caveats

**Observational Constraints:**
- Limited by weather and atmospheric transparency
- Depth varies significantly with moon phase and seeing conditions
- Fixed observing cadence may miss rapid transients occurring between survey passes
- Some sky regions have longer observation gaps due to solar avoidance constraints

**Detection Limits:**
- Magnitude limits (~20 mag) restrict discovery to relatively nearby events
- Host galaxy light can obscure faint transients
- Stellar crowding affects detection in dense regions (Galactic plane)

**Spectroscopic Follow-up:**
- Limited spectrograph capacity; not all discoveries can be immediately classified
- Requires coordination with external facilities for full follow-up
- Some faint transients remain unclassified

**Data Quality Issues:**
- Image subtraction artifacts from variable stars and crowded fields
- Astrometric uncertainties affect source identification
- Cosmic ray and satellite contamination in images
- False positives from artifacts and variable stars

**Systematic Uncertainties:**
- Photometric zero-point variations with atmospheric conditions
- PSF variations across field of view
- Reference image quality affects image subtraction performance
- Calibration dependencies on standard star observations

---

## Connections to Other Work

**Related Surveys:**
- Complements Pan-STARRS and ASAS-SN surveys in optical transient discovery
- Follows legacy of Palomar Transient Factory (PTF), predecessor to ZTF
- Coordinates with Swift, Fermi, and LIGO for multi-messenger astronomy
- Integrates with gravitational wave detector follow-up networks

**Spectroscopic Infrastructure:**
- Uses multiple spectrographs: NOT, P200, TNG, DOLORES, ALFOSC, DCT, APO
- Integrated with international spectroscopic follow-up network

**Community Integration:**
- Alerts distributed to astronomical community in real-time
- Enables rapid telescope allocation for follow-up observations
- Coordinates with neutrino and gravitational wave networks

---

## Open Questions / Future Work

**Science Opportunities:**
- Systematic characterization of transient populations
- Discovery of rare and exotic transient classes
- Understanding explosion mechanisms in supernovae and kilonovae
- Temporal behavior of tidal disruption events
- Detection of electromagnetic counterparts to gravitational wave events

**Technical Improvements:**
- Enhanced real-time processing capabilities
- Improved image subtraction for crowded fields
- Expanded spectroscopic follow-up capacity
- Machine learning classification for rapid transient sorting
- Extended survey depth and cadence optimization

**Sample Completeness:**
- Characterizing detection efficiency as function of magnitude and transient type
- Understanding selection effects in discovered population
- Systematic survey of variable stars
- Long-term monitoring of discovered sources

---

## Relevance to RV/Transit Research

**Moderate to Limited Direct Relevance:**

This survey is primarily optimized for **transient detection** (supernovae, kilonovae, tidal disruption, asteroids) rather than exoplanet characterization. However, some connections exist:

**Potential Applications:**
- Host star characterization for exoplanet host stars using multi-band photometry
- Identification of stellar activity and variability that affects radial velocity measurements
- Discovery of host star properties and stellar companions
- Long-term photometric monitoring relevant to precise transit ephemeris
- Detection of stellar flares and activity cycles

**Limited Direct Use:**
- Survey cadence (3 nights) not optimized for transit detection (~hours)
- Magnitude limits and photometric precision adequate but not optimal for transit photometry
- Not designed for exoplanet discovery or characterization
- Better suited for time-domain stellar astrophysics than precise radial velocity science

**Complementary Role:**
- Provides context on host star properties for RV/transit surveys
- Can identify stellar variability that contaminates RV signals
- Useful for characterizing background stars in crowded fields
- Helps assess stellar activity levels affecting RV measurements

---

## Detailed Section Notes

**Introduction & Motivation:**
- Time-domain astronomy reveals new physics and transient phenomena
- Rapid discovery enables multi-wavelength follow-up
- Previous surveys (PTF) demonstrated value of wide-field transient discovery
- ZTF represents significant improvement in discovery rate and depth

**Instrumentation (Section 2):**
- 48-inch telescope provides excellent light-gathering power
- 47 deg² field of view enables efficient sky coverage
- Filter design optimized for supernova colors and transient detection
- Dual-arm spectrograph allows immediate classification spectroscopy
- 16-megapixel detector provides high resolution and sensitivity

**Survey Design (Section 3):**
- Northern hemisphere priority with flexible southern coverage
- Rolling cadence allows systematic sky coverage
- Scheduling algorithm optimizes depth vs. area trade-off
- Public alert stream enables community follow-up
- ~1000 alerts per night shows significant discovery rate

**Data Processing (Section 4):**
- Automated pipeline processes images within minutes
- Image subtraction critical for finding transients in crowded fields
- Real-time alert system enables rapid response
- Photometric calibration against SDSS ensures consistency
- Astrometric accuracy sufficient for source identification

**Transient Detection & Classification (Section 5):**
- Multi-wavelength follow-up improves classification
- Spectroscopy provides definitive source type identification
- Light curve shapes aid in transient classification
- Candidate vetting reduces false positive rate

**Supernova Results (Section 6):**
- Paper focuses on ZTF18aaayemw as detailed case study
- Multiple filter observations enable photometric classification
- Spectroscopic follow-up from multiple facilities
- Detailed light curve characterization
- Demonstrates capability to discover and characterize SNe

**Performance & Statistics:**
- Successfully discovering and classifying transients at design specifications
- Alert rate manageable for follow-up community
- Spectroscopic follow-up confirms discoveries and enables science
- Early results demonstrate scientific productivity

---

## Summary for Quick Reference

**ZTF is a wide-field time-domain survey designed to discover transient and variable objects across the sky using systematic imaging and rapid spectroscopic follow-up. It achieves magnitude limits of ~20 mag over 47 square degrees with a 3-night cadence, producing ~1,000 alerts nightly. The system has proven successful at discovering supernovae, kilonovae, and other transients with real-time public alert distribution enabling rapid multi-wavelength follow-up. While not optimized for exoplanet science, ZTF provides useful context on host star properties and variability for radial velocity and transit research.**
