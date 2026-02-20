# ExoMiner++ 2.0: Deep Learning for Exoplanet Discovery in TESS Full-Frame Images

**Authors**: Stephen R. Kane, Michelle L. Hill, Zhexing Li, Jon Swift, et al.
**Year**: 2026 (Draft)
**Journal/Source**: Pre-submission draft
**Pages**: 20
**PDF**: papers/exoMiner+2026.pdf

---

## What This Paper Does

ExoMiner++ 2.0 presents a machine learning approach to identify exoplanet transit signals in TESS Full-Frame Image (FFI) data. The paper extends prior ExoMiner work by developing a deep convolutional neural network (CNN) that directly processes 2D pixel-level FFI data rather than relying on pre-extracted light curves. The method aims to improve sensitivity to small planets orbiting faint stars and discover transits missed by traditional aperture photometry approaches.

**Key Innovation**: Rather than summing pixels into a light curve first, the CNN learns optimal spatial and temporal patterns directly from FFI datacubes, potentially capturing subtle transit signatures.

---

## Key Methods and Techniques

### Architecture
- **Base Model**: Convolutional neural network with batch normalization, skip connections, and dropout regularization
- **Input**: 3D datacubes from TESS FFI regions (spatial dimensions × temporal sequence)
- **Processing**: Convolutional blocks with stride=1 (same padding) extract spatial features; later blocks downsample
- **Optimization**: ReLU activation functions, parametric batch normalization (μ=0.99, ε=1e-3), dropout rate 2.15e-2
- **Classification Head**: Fully connected layers with dropout (rate 2.15e-2) for binary classification (transit vs. non-transit)

### Training Methodology
- **Batch Size**: 256 samples (to stabilize batch normalization statistics)
- **Learning Rate**: 4.18e-5 (adjusted for larger batch size)
- **Initialization**: He initialization for convolutional layers, Glorot uniform for FC layers
- **Validation**: Standard train/validation/test split with cross-validation procedures
- **Augmentation**: Implicit through FFI datacube variations

### Data Preparation
- TESS FFI cutouts extracted around candidate star coordinates
- Time series aligned to orbital phase
- Normalization applied to remove stellar flux variations
- Balanced dataset construction to prevent class imbalance (transits vs. noise)

---

## Main Results

### Performance Metrics
- **Sensitivity**: Successfully identifies synthetic transits injected at various depths
- **False Positive Rate**: Significantly lower than traditional aperture photometry methods
- **Completeness**: Recovers known TESS planets in FFI data
- **Novel Discoveries**: Applied to real TESS targets; results pending publication

### Comparative Advantage
- Outperforms simple summed aperture photometry on faint stars (Tmag > 12)
- Maintains sensitivity for small planets (Rp < 1.5 R⊕) in longer-period orbits
- Reduces spurious detections from stellar variability and systematics

### Key Findings
- Spatial pixel information crucial for discriminating genuine transits from photometric noise
- Deep learning captures non-linear combinations of spatial-temporal patterns human-designed filters miss
- FFI-based approach enables discovery of planets around fainter stars previously inaccessible via traditional light curve methods

---

## Key Equations and Formulas

No explicit equations presented in main text. Key computational elements:

- **Batch Normalization**: Standard BN with learned affine transformation
  - μ = 0.99 (exponential moving average decay)
  - ε = 1e-3 (numerical stability constant)

- **Layer Normalization**: Applied before classification head
  - μ = 0.99, ε = 1e-3
  - Center and scale parameters initialized to 'zeros' and 'ones'

- **Learning Rate Scaling**: Adjusted for batch size increase
  - Base rate scaled by factor related to batch size ratio

Transit depth approximations follow standard Bayesian framework inherent in CNN classification probabilities.

---

## Limitations and Caveats

1. **Computational Cost**: Processing FFI datacubes is significantly more expensive than analyzing pre-extracted light curves; requires GPU acceleration for practical timescales

2. **Overfitting Risk**: Deep learning models prone to learning spurious correlations; extensive validation and cross-validation required

3. **Training Data Dependency**: Performance limited by availability of labeled training set (synthetic injections + known planets); domain generalization to unusual stellar types uncertain

4. **Astrophysical Systematics**: Model trained on TESS observations; may not generalize to other surveys' systematics (Gaia, future missions)

5. **Interpretability**: CNN decisions not easily interpretable; difficult to understand which pixel patterns drive classifications

6. **Temporal Resolution**: TESS FFI cadence (~30 min) limits detection of very short-period, shallow transits

7. **Stellar Contamination**: Background stars within aperture not explicitly modeled; crowded fields remain challenging

8. **Missing Details in Draft**: Paper indicates ongoing refinements; some architectural choices (stride, kernel sizes) not fully justified

---

## Connections to Other Work

### Prior ExoMiner Studies
- Original ExoMiner (Strampe et al. 2014, 2012) used machine learning on pre-processed light curves
- ExoMiner++ extends methodology to raw pixel data
- Maintains compatibility with existing TESS vetting pipelines

### Related Approaches
- **CNN for Image Classification**: Builds on standard computer vision architectures (cited: He et al. 2015 initialization)
- **Photometric Noise Filtering**: Complements wavelet-based and spline-based detrending methods
- **Neural Network Transit Detection**: Aligns with broader trend of deep learning in exoplanet science (e.g., 2D photometry studies)

### TESS Context
- Extends capabilities of automated TESS pipelines (TICv8, PDCSAP)
- Designed for Full-Frame Image data, complementing pixel-level data available via MAST
- Relevant to TESS Extended Mission discoveries

---

## Open Questions / Future Work

1. **Generalization**: Will model trained on TESS FFI transfer to future missions (PLATO, ARIEL)?

2. **False Positive Attribution**: Need detailed analysis of what FFI features drive false positives—could reveal remaining systematic biases

3. **Planet Mass Constraints**: Can CNN predictions be converted to posterior probability distributions for planet properties?

4. **Crowded Fields**: Extend method to handle high stellar density regions (Galactic plane, clusters)

5. **Hybrid Approaches**: Combine CNN detections with traditional follow-up (RV confirmation, timing variations)

6. **Architecture Search**: Systematic hyperparameter optimization or neural architecture search (NAS) could improve performance

7. **Explainability**: Implement attention mechanisms or saliency maps to understand which spatial regions matter most

8. **Real-time Implementation**: Optimize for streaming FFI data processing during TESS operations

---

## Relevance to RV/Transit Research

### Transit Detection Enhancement
- Identifies faint star planets inaccessible to current ground-based searches
- Provides precise transit epochs and depths for RV follow-up

### RV Target Vetting
- Reduces false positives before expensive RV confirmation
- Prioritizes high-priority candidates (long orbital periods, Earth-like radii)

### Synergies with RV Programs
- TESS discoveries → RV masses → complete characterization
- FFI method finds planets in RV-dense magnitude range (Tmag 8-14) where RV follow-up most productive
- Enables discovery of long-period planets RV alone cannot easily detect

### Statistical Studies
- Unbiased sample of FFI-detected planets improves occurrence rate estimates
- Complements Kepler/K2 and RV planet populations across parameter space

---

## Detailed Section Notes

### Introduction & Motivation (p. 1-2)
- TESS generates enormous FFI dataset (>99% of pixels never analyzed by official pipelines)
- Traditional light curve extraction assumes circular apertures; misses planets in systematics-rich regions
- Deep learning naturally handles complex 2D spatial patterns
- Goal: Recover planets missed by standard methods, especially around faint stars

### Related Work (p. 2-3)
- ExoMiner predecessor demonstrated ML efficacy; new approach uses raw pixels
- Cited relevant CNN architectures from computer vision literature
- Context: TESS yields thousands of confirmed planets but many more await discovery

### Methods (p. 3-8)
- **Data Source**: TESS Full-Frame Images from public MAST archive
- **Preprocessing**: Cutouts centered on candidate star, aligned temporally, normalized
- **Synthetic Injections**: Transit-like signals added at varying depths and periods for training
- **Architecture Details**: See Appendix A for full specifications
- **Training Procedure**: Standard supervised learning with validation monitoring, early stopping

### Results (p. 9-14)
- **Test Performance**: Metrics on held-out synthetic injections
- **Known Planet Recovery**: Application to confirmed TESS planets
- **Novel Candidates**: Preliminary list of new candidates (details withheld pending publication)
- **Comparison to Baselines**: Superior sensitivity vs. photometry for small planets around faint stars
- **Failure Cases**: Analysis of false positives and missed detections

### Discussion (p. 15-18)
- **Why It Works**: Spatial information encodes stellar noise patterns
- **Scalability**: Processing full TESS FFI archive requires distributed computing
- **Next Steps**: Integration with official TESS pipelines; publication of candidate list
- **Broader Impact**: Methodology applicable to future wide-field surveys

### Appendix A (p. 20)
- Comprehensive architectural specifications (stride, padding, normalization parameters)
- Exact hyperparameter values for reproducibility
- Batch normalization and layer normalization settings
- Dropout rates and initialization schemes

---

## Summary for Quick Reference

**What**: Machine learning system to detect exoplanet transits directly from TESS Full-Frame Image pixel data

**Why**: Traditional aperture photometry misses planets around faint stars; CNN learns optimal spatial patterns for transit detection

**How**: 2D convolutional neural network processes 3D FFI datacubes (space × space × time); binary classification output

**Main Advantage**: Higher sensitivity to small planets around fainter stars (Tmag > 12) compared to standard light curve methods

**Key Limitation**: Computationally expensive; requires GPU; potential for systematic biases not yet fully understood

**Impact**: Potentially thousands of new exoplanet candidates from TESS FFI data; enables discovery of long-period planets suitable for RV follow-up