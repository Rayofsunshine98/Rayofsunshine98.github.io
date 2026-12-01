---
permalink: /research/
title: "Research Projects"
---

## Slow-moving Landslide InSAR Detection Engine (SLIDE): Automated InSAR Screening for Slow-moving Landslide Detection

*Remote Sensing · Computer Vision · Data Science · Machine Learning* \| 2026 – Present

Slow-moving landslides threaten transportation corridors, pipelines, and communities across Western Canada, contributing to landslide-related costs of up to $450 million annually, yet the terrain most at risk is remote and largely unmonitored by ground-based methods. SLIDE is a modular, automated workflow that converts satellite Interferometric Synthetic Aperture Radar (InSAR) ground-displacement measurements into actionable landslide detections at regional scale.

The workflow proceeds in three stages: candidate generation from InSAR displacement data using fixed thresholding, statistical outlier detection, and image-processing techniques; contextualisation of each candidate against terrain semantics (slope, aspect, and curvature derived from a digital elevation model) to separate genuine slope movement from noise; and screening and verification against a reference inventory of known landslides. Performance is quantified using accuracy, precision, recall, and F1-score.

Applied to a pilot study area in the Thompson River Valley, British Columbia, the workflow achieved high accuracy and recall within a regional dataset containing millions of individual measurement points. This is the first automated InSAR-based landslide detection workflow developed and validated for Canadian conditions; existing tools have been developed and validated only in Europe and China.

Industry collaboration with BGC Engineering Inc., Enbridge Pipelines Ltd · [GeoQuebec 2026 conference paper](https://www.researchgate.net/publication/414503582_Automating_InSAR_Data_Processing_for_Slow-_moving_Landslide_Detection_using_Machine_Learning_-A_update_on_Work_Progress) · Geohazards Connection Conference 2026 presentation · journal manuscript under review · **Falling Walls Lab Edmonton 2026 finalist** [recording](https://www.youtube.com/live/5ufbP1ozouQ)

## BeaverSeek: Beaver Pond Identification and Monitoring with Remote Sensing Imageries

*Remote Sensing · Data Science · Machine Learning* \| 2026 – Present

Ponded water behind beaver dams is an under-recognised but costly cause of railway track flooding and washouts. Operators currently locate and monitor dams through helicopter overflights and ground surveys, which are expensive, intermittent, and difficult to scale.

This project assembles and manually verifies a beaver dam dataset from optical satellite imagery across North America, and develops a machine learning based framework that identifies beaver ponds, monitors their extent over time and classifies their hazard risk to adjacent infrastructure. Principal methodological challenges are imagery resolution compatibility with beaver dam dimensions, high temporal variability of dam features, and discrimination between beaver ponds and natural ponded water.

A short summary here: [link](https://youtu.be/RQXVDBImYUg)


Industry collaboration with Canadian National Railway, Canadian Pacific Kansas City Railway and Transport Canada

## Bayesian Inference for Rock Scour Parameter Calibration with Machine Learning

*Bayesian Inference · Machine Learning · Active Learning · Uncertainty Quantification* \| 2026 – Present

Rock scour prediction depends on parameters that cannot be measured directly and are only weakly identified by the observations available, so a deterministic calibrated value can misrepresent what is actually known. This work utilises the Bayesian Markov Chain Monte Carlo (MCMC) algorithm to infer probable distribution of parameters and evaluate relations between rock materials, propagating observational and model uncertainty into the parameter posterior.

Each forward evaluation of the physical scour model can be computationally expensive to embed directly within a sampling algorithm in MCMC. Machine learning models are used as surrogates for the physics-based simulation models to reduce computation cost and ultimately render full posterior sampling tractable.

Industry collaboration with BGC Engineering Inc · abstract accepted by the 95th ICOLD Annual Meeting in South Korea

## Systematic Evaluation of LSTM Models for Daily Streamflow Forecasting

*Deep Learning · Hydrology · Streamflow Forecast* \| 2024 – 2025

Accurate streamflow forecasting in snowmelt-dominated headwaters is critical for flood mitigation, reservoir operations, and water resource management, yet remains challenging due to non-linear interactions among snowmelt dynamics, meteorological forcing, and watershed hydrology. This study evaluates Long Short-Term Memory (LSTM) models for daily streamflow prediction in three watersheds of southwestern Alberta and systematically examines the sensitivity of model performance to key configuration decisions including timestep selection, feature engineering, seasonal period, adjacent gauge inclusion, weather forecasting, and attention mechanisms.

Results demonstrate high predictive accuracy of up to 0.98 NSE for typical daily streamflow when the models are optimally configured. However, all models substantially underpredicted a 1995 extreme flood event by 44–78%, reflecting the inherent challenge of predicting rare events with imbalanced training data. The extreme-event underprediction was found to be masked by aggregate evaluation metrics over a typical flow period, necessitating a separate evaluation with the extreme event in LSTM performance evaluation. These findings provide guidance for configuring LSTM models for small watersheds and highlight data augmentation and uncertainty quantification as future directions for improving extreme event predictions.


Presented at CWRA 2025 National Conference · Journal manuscript [published](https://www.mdpi.com/2306-5338/13/11/302?utm_source=researchgate.net&utm_medium=article)

## Machine Learning Prediction of Wildfire Occurrence in Alberta

*Classification · Machine Learning  · Data Science · Wildfire* \| 2024

Wildfire occurrence prediction is a severely class-imbalanced, spatially structured classification problem in which the choice of evaluation metric materially determines which model appears to perform best. This collaborative project, developed with mechanical engineering graduate students and extended beyond its originating coursework, compared machine learning algorithms for Alberta wildfire occurrence prediction and evaluated their performance systematically rather than reporting a single aggregate score.

Presented at [Upperbound 2024](https://www.researchgate.net/publication/400119760_Machine_Learning_Algorithms_for_Alberta_Wildfire_Occurrence_Prediction_and_Performance_Evaluation#fullTextFileContent), Alberta's artificial intelligence conference, Edmonton
