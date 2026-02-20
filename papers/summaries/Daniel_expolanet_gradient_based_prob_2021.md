# exoplanet: Gradient-based probabilistic inference for exoplanet data & other astronomical time series

**Authors**: Foreman-Mackey, D., Luger, R., Agol, E., Barclay, T., Bouma, L. G., Brandt, T. D., Czekala, I., David, T. J., Dong, J., Gilbert, E. A., Gordon, T. A., Hedges, C., Hey, D. R., Morris, B. M., Price-Whelan, A. M., & Savel, A. B.
**Year**: 2021
**Journal/Source**: The Journal of Open Source Software, 62(6), 3285
**Pages**: 7
**PDF**: papers/Daniel_expolanet_gradient_based_prob_2021.pdf

---

## What This Paper Does

**exoplanet** is an open-source Python toolkit for probabilistic modeling and inference of astronomical time series, with primary focus on exoplanet data. It extends PyMC3 (a flexible probabilistic programming language) to enable rigorous Bayesian analysis of large, high-dimensional exoplanet datasets.

The toolkit handles diverse observational data:
- Transit photometry (space-based: Kepler, TESS)
- Radial velocity measurements
- Astrometry
- Time-domain photometry

Key innovation: Supports differentiation of all model components through automatic differentiation (via aesara), enabling gradient-based inference algorithms that scale to complex, high-dimensional problems.

---

## Key Methods and Techniques

### Core Methodology
- **Gradient-based inference**: Leverages automatic differentiation for fast, accurate gradient computation
- **PyMC3 integration**: Built on top of a mature probabilistic programming framework
- **Full model flexibility**: Differentiable implementations of astronomical operations

### Inference Algorithms Enabled
- Gradient-based sampling (more efficient than traditional methods for high-dimensional spaces)
- Automatic Differentiation Variational Inference (ADVI)
- Hamiltonian-based sampling

### Computational Advantages Over Alternatives
- Gradients computed analytically via automatic differentiation, not finite-difference approximation
- Faster evaluation than finite-difference methods
- More numerically stable
- Enables model optimization and uncertainty quantification

---

## Main Results

### Paper Does Not Present Empirical Results
This is a **software paper**, not a research paper. Instead, it demonstrates the toolkit's capabilities through two case studies:

**Case Study 1**: Light curve fitting
- Fits transit light curves from Kepler space telescope data
- Shows residuals and model fit quality

**Case Study 2**: Radial velocity analysis
- Fits phase-folded radial velocity time series
- Demonstrates multi-instrument simultaneous fitting
- Shows ability to handle data from different observatories with different instruments

Both examples available as executable Jupyter notebooks in the "Case Studies" gallery at gallery.exoplanet.codes.

---

## Key Equations and Formulas

*No new derivations presented.* The paper references existing astronomical models:

- **Kepler's equation**: Solved efficiently using algorithm from Raposo-Pulido & Peláez (2017)
- **Limb darkening**: Integrated transit light curves with polynomial limb darkening (Agol et al., 2020)
- **Eccentricity distributions**: Parametrized via Kipping (2013a) for beta distributions
- **Gaussian Process regression**: For stellar variability modeling via celerite algorithm

---

## Limitations and Caveats

### Scope Limitations
- Focuses on probabilistic Bayesian inference; not a general-purpose exoplanet modeling tool
- Requires users to specify model structure and priors
- Not designed as a "push-button" analysis tool

### Computational Considerations
- Gradient-based methods have computational/conceptual advantages but can be slower for low-dimensional problems
- Requires implementation of differentiable versions of all model operations
- Best suited for problems where gradient computation overhead is justified

### Not Covered
- Paper does not compare computational speed versus alternative tools in detail
- Limited discussion of edge cases or failure modes
- No systematic performance benchmarking across different problem classes

---

## Connections to Other Work

### Predecessor Tools
**exoplanet** builds on and improves over:
- EXOFAST (Eastman et al., 2013) - Fast exoplanet fitting
- EXOFASTV2 (Eastman et al., 2019) - Generalized version
- radvel (Fulton et al., 2018) - Radial velocity modeling
- juliet (Espinoza et al., 2019)
- allesfitter (Günther & Daylan, 2021)
- orbitize (Blunt et al., 2020) - Eclipsing binary systems
- JKTEBOP, eb, PHOEBE - Various specialized tools

### Software Ecosystem
**exoplanet** is part of a coordinated ecosystem:
- **exoplanet-core**: Differentiable implementations of orbital calculations
- **celerite2**: Gaussian Process regression (updated celerite algorithm)
- **pymc3-ext**: PyMC3 helper functions
- **rebound-pymc3**: N-body orbit integration interface
- ArviZ (Kumar et al., 2019) - Bayesian inference visualization
- AstroPy (Astropy Collaboration et al., 2018, 2013) - Astronomical utilities

### Dependencies
Built on:
- PyMC3 (probabilistic programming)
- aesara (automatic differentiation engine)
- NumPy (numerical computing)
- JAX (compiled numerical computing)

---

## Open Questions / Future Work

### Implicit Future Directions (Not Explicitly Stated)
1. **Higher-level interfaces**: Current implementation emphasizes flexibility over ease-of-use; potential for simplified interfaces for common use cases

2. **Performance optimization**: Gradient computation can be optimized further; room for compiled backends

3. **Expansion to new data types**: Could extend to other time-domain astronomy applications (stellar variability, supernovae, etc.)

4. **Educational tools**: Better documentation and tutorials for teaching probabilistic inference to astronomers

5. **Ecosystem maturation**: Continued development of supporting libraries (celerite, pymc3, aesara/ArviZ)

---

## Relevance to RV/Transit Research

### Direct Applications

**Transit Photometry**
- Kepler equation solver with efficient implementation
- Limb-darkened transit light curves
- Multi-instrument simultaneous fitting
- Stellar variability modeling via Gaussian Processes

**Radial Velocity Analysis**
- Full probabilistic framework for RV fitting
- Handles systematic uncertainties
- Incorporates stellar activity effects
- Joint modeling with other datasets

### Key Advantages for RV/Transit Work
- **Joint fitting**: Simultaneously analyze transit + RV + astrometry data
- **Uncertainty quantification**: Full posterior distributions, not just point estimates
- **Model flexibility**: Custom models for specific systems
- **Scalability**: Handles large datasets (hundreds of observations) efficiently
- **Reproducibility**: Open-source, well-documented code

### Limitation for Quick Analysis
- More complex setup than specialized RV tools
- Requires understanding of Bayesian inference and PyMC3
- Best suited for detailed characterization, not quick surveys

---

## Detailed Section Notes

### The exoplanet Software Ecosystem

**Primary Library: exoplanet**
- Special functions for exoplanet analysis (spherical geometry, orbits, eccentricity distributions)
- Eccentricity parametrization (Kipping 2013a, Van Eylen et al. 2019)
- Limb darkening (Kipping 2013b)
- Exposure-time integrated transit light curves

**exoplanet-core**
- Efficient, differentiable implementations requiring compilation for performance
- Kepler equation solver (Raposo-Pulido & Peláez 2017)
- Limb-darkened transit light curves (Agol et al., 2020)
- Implementations in NumPy and JAX (Bradbury et al., 2018)

**celerite2**
- Updated implementation of celerite algorithm (Foreman-Mackey 2017, 2018)
- Scalable Gaussian Process regression for time series
- Supports NumPy, JAX, and PyMC3
- Generalizations to newer celerite variants (Gordon et al., 2020)

**pymc3-ext**
- Helper functions making PyMC3 more amenable to astronomical workflows
- Tuning schedule for PyMC3 sampler (based on Stan project methodology)
- Better performance with correlated parameters

**rebound-pymc3**
- Interface between REBOUND (Rein & Liu 2012) and PyMC3
- Enables full N-body orbit integration in probabilistic models
- REBOUNDx (Tamayo et al., 2020) for dissipative forces

---

### Documentation & Case Studies

**Documentation Approach**
- Main documentation at docs.exoplanet.codes (hosted on ReadTheDocs)
- Tutorials automatically executed on every GitHub push/pull request
- Ensures compatibility with current code version
- Related project celerite2 at celerite2.readthedocs.io

**Case Studies**
- Located at gallery.exoplanet.codes
- Executed weekly (lower cadence than tutorials due to computational cost)
- Examples demonstrate capabilities on real datasets
- Jupyter notebooks with full analyses reproducible by users

---

### Differentiation as Key Innovation

**Comparison to Other Tools**
- Most existing tools focus on high-level interface for model design and fitting
- exoplanet emphasizes differentiation as core capability
- Enables algorithms like ADVI and gradient-based optimization
- Necessary for modern, scalable inference on high-dimensional problems

**Gradient Computation Strategy**
- Uses aesara (previously Theano) automatic differentiation framework
- Gradients computed symbolically, not via finite differences
- Numerically stable and accurate
- More efficient to evaluate than finite-difference approximations

**Practical Impact**
- Enables No U-Turn Sampling (Hoffman & Gelman 2014)
- Enables Automatic Differentiation Variational Inference (Kucukelbir et al., 2017)
- Allows efficient model optimization
- Useful for mapping out degeneracies, finding multiple modes in posterior

---

### Acknowledgments & Funding

**Support**
- Astronomical Data Group at Flatiron Institute (feedback throughout development)
- Exostar19 program at Kavli Institute for Theoretical Physics, UC Santa Barbara
- National Science Foundation Grant No. NSF PHY-1748958

**Software Foundation**
- Built on ArviZ (Kumar et al., 2019) and AstroPy (Astropy Collaboration)

---

## Summary Statistics

- **Publication Date**: June 22, 2021 (submitted May 4, 2021)
- **Journal**: Journal of Open Source Software (JOSS)
- **DOI**: 10.21105/joss.03285
- **License**: Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Citation Count**: 64+ (as of paper publication date)
- **Author Affiliations**: 18 institutions across USA (and international collaborators)
- **Code Repository**: https://github.com/exoplanet-dev/exoplanet
- **Documentation**: https://docs.exoplanet.codes
- **Case Studies**: https://gallery.exoplanet.codes
