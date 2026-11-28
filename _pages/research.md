---
permalink: /research/
title: "Research Projects"
---

**Machine Learning x Civil Engineering**

Six active and completed projects. Each one starts from a problem an engineer or operator actually has, and ends with a model that runs at the scale the problem occurs at.

## Slow-moving Landslide InSAR Detection Engine (SLIDE)

*Remote sensing · Computer vision* — Flagship · Ongoing

Slow-moving landslides creep for years before they fail, and the terrain most at risk is remote and unmonitored. Satellite radar sees the movement — but a single regional dataset holds **millions of measurement points**, far past what anyone can screen by hand.

SLIDE converts InSAR ground-displacement data into ranked landslide detections. The Stage I of the SLIDE development entails building a heuristic baseline that can be compared against by future development of machine learning module. The heuristic module works in three stages: candidate generation with three optional strategies: fixed thresholding, statistical outlier detection, or image-processing techniques; verify these candidates by contextualisation against terrain attributes derived from a digital elevation model, such as slope, aspect, curvature.

**Methods:** InSAR · Image processing · Spatial statistics · DEM terrain analysis · Python

Thompson River Valley, BC · with **BGC Engineering Inc.** · Mitacs Accelerate ($50k, 2026–27) · GeoQuebec 2026 paper · journal manuscript under review · **Falling Walls Lab Edmonton 2026 finalist** (1 of 13)

## Beaver dam & pond detection along rail corridors

*Deep learning · Earth observation* — Ongoing

Water ponded behind beaver dams washes out track and floods rail corridors. Operators currently find them with helicopter overflights and ground surveys — expensive, intermittent, and impossible to scale.

I am assembling and manually verifying a continent-scale beaver dam dataset from optical satellite imagery, training models to identify dams automatically, and building a separate monitoring framework that tracks pond extent through time and classifies hazard risk to adjacent infrastructure. The hard parts are imagery resolution versus dam size, high temporal variability, and telling beaver ponds apart from natural ponded water.

**Methods:** CNNs · Semantic segmentation · Optical imagery · Change detection · Dataset curation

With engineers at **Canadian National Railway** and **Canadian Pacific Kansas City** · tested along active corridors

## Bayesian calibration of rock scour parameters

*Bayesian inference · Surrogate modelling* — Collaborative

Rock scour models depend on parameters that cannot be measured directly and are only weakly identified by the observations available — the honest answer is a posterior distribution, not a single calibrated value.

This work frames parameter estimation as Bayesian inference, propagating observational and model uncertainty into the parameters themselves rather than hiding it in a deterministic fit. Because each forward evaluation of the physical model is far too expensive to run inside a sampler, a **machine learning surrogate** stands in for it, making full posterior sampling computationally tractable.

**Methods:** Bayesian inference · MCMC · Surrogate models · Uncertainty quantification · Parameter calibration

## Wildfire occurrence prediction in Alberta

*Classification · Model evaluation* — Completed

Predicting where and when wildfires ignite across a province is a badly imbalanced, spatially structured classification problem — and one where the choice of evaluation metric quietly decides which model looks best.

A cross-disciplinary project with mechanical engineering graduate students, comparing machine learning algorithms for Alberta wildfire occurrence and systematically evaluating their performance rather than reporting a single headline score. Presented at **Upperbound 2024**, Alberta's AI conference.

**Methods:** Ensemble methods · Class imbalance · Feature analysis · Cross-validation · scikit-learn

Upperbound 2024, Edmonton · multidisciplinary team

## Systematic evaluation of LSTMs for streamflow forecasting

*Deep learning · Time series* — Published

The literature keeps proposing new architectures for rainfall–runoff modelling. My M.Eng. research asked a less fashionable question: in snowmelt-dominated headwater watersheds, how much of the performance actually comes from the architecture — and how much from configuration?

I designed and implemented multi-input LSTM architectures, ensemble frameworks, hybrid LSTM–XGBoost models, and uncertainty-aware forecasting systems, then compared them under a controlled protocol with log-transformation correction, deliberate feature engineering, uncertainty decomposition, and refined scaling strategies. The finding is in the title of the manuscript: *Configuration Over Architecture*.

**Methods:** LSTM · XGBoost · Ensembles · Uncertainty decomposition · PyTorch · Hydrology

Oldman Reservoir Basin, southwestern Alberta · CWRA 2025 National Conference · [Published](https://www.researchgate.net/publication/417857049_Configuration_over_Architecture_Deep_Learning_Models_for_Daily_Streamflow_Forecasting_in_Snowmelt-Dominated_Watersheds_of_Southwestern_Alberta)

## Cross-lingual knowledge graph for tailings & mine waste

*NLP · Knowledge graphs* — Ongoing

Decades of geotechnical knowledge sit in unstructured technical reports written in several languages, effectively unqueryable.

A human-centred information extraction pipeline that builds a domain-specific, multilingual knowledge graph for geotechnical engineering — open information extraction over technical text, entity and relation normalisation across languages, and expert-in-the-loop verification where automated extraction is not trustworthy enough to stand alone.

**Methods:** Open IE · Hugging Face · Transformers · Multilingual NLP · Knowledge graphs

Tailings and Mine Waste 2026, Colorado · abstract accepted
