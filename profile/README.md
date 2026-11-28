<h1 align="center">Raymond Xu</h1>

<p align="center">
  <b>Machine learning for geohazards, remote sensing, and water resources</b><br>
  M.Sc. Civil Engineering (AI/ML focus) · University of Alberta · P.Eng. · PE
</p>

<p align="center">
  <a href="https://rayofsunshine98.github.io/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-rayofsunshine98.github.io-1f6f8b?style=flat-square"></a>
  <a href="https://www.linkedin.com/in/raymond-x-30591a17b"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-raymond--x-0a66c2?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="mailto:raymond.xu@ualberta.ca"><img alt="Email" src="https://img.shields.io/badge/Email-raymond.xu%40ualberta.ca-b5622f?style=flat-square"></a>
</p>

---

I build machine learning systems that turn satellite, climate, and sensor data into
decisions engineers can act on.

Before going back to school full time I spent five years in practice — geotechnical and
hydrotechnical engineering across Canada, the United States, and the Dominican Republic —
making consequential calls from data that was variable, incomplete, and noisy. That is why
I now build models instead of only consuming them, and why I judge my work by whether a
practitioner would deploy it rather than by whether it tops a benchmark.

**Currently:** M.Sc. at the University of Alberta with Dr. Renato Macciotta, on a
Mitacs Accelerate project with BGC Engineering.

## Research

| Project | Problem | Approach | Status |
|---|---|---|---|
| **SLIDE** — InSAR landslide screening | Slow-moving landslides creep for years before failing; a regional InSAR dataset holds millions of points, far past manual screening | Candidate generation (thresholding, statistical outliers, image processing) → DEM terrain-semantic context → verification against a landslide inventory | **>0.85 accuracy and recall**; GeoQuebec 2026 paper; journal manuscript in review |
| **Beaver dam & pond detection** | Ponded water washes out rail track; operators rely on helicopter overflights | Deep learning on optical satellite imagery + pond-extent change monitoring and hazard classification | Ongoing, with CN and CPKC |
| **Bayesian rock scour calibration** | Scour parameters can't be measured directly and are only weakly identified by observations | Bayesian inference for parameter estimation, with an ML surrogate standing in for the expensive forward model so posterior sampling is tractable | Collaborative |
| **Wildfire occurrence prediction** | Badly imbalanced, spatially structured classification where the metric silently picks the winner | Comparison and systematic performance evaluation of ML algorithms for Alberta wildfire occurrence | Presented at Upperbound 2024 |
| **LSTM streamflow forecasting** | How much of rainfall–runoff performance is architecture, and how much is configuration? | Multi-input LSTMs, ensembles, hybrid LSTM–XGBoost, uncertainty-aware forecasting; log-transform correction, uncertainty decomposition | [*Configuration over Architecture*](https://www.researchgate.net/publication/417857049_Configuration_over_Architecture_Deep_Learning_Models_for_Daily_Streamflow_Forecasting_in_Snowmelt-Dominated_Watersheds_of_Southwestern_Alberta) — published |
| **Cross-lingual knowledge graph** | Decades of geotechnical knowledge locked in unstructured multilingual reports | Open information extraction + expert-in-the-loop verification into a domain knowledge graph | Tailings & Mine Waste 2026 |

## Toolkit

```text
ML / DL      CNNs · LSTMs · Bayesian neural nets · XGBoost · SVR · ensembles · RL · PU learning
Inference    Bayesian inference · MCMC · surrogate modelling · uncertainty quantification
NLP          Hugging Face · transformers · Open IE · knowledge graphs · multilingual pipelines
Geospatial   InSAR · optical satellite imagery · DEM & terrain analysis · change detection · GDAL · ArcGIS
Languages    Python (NumPy, pandas, PyTorch, scikit-learn) · R · SQL · JavaScript · VBA
Engineering  HEC-RAS · PCSWMM · GeoStudio · SLIDE2/3 · GoldSim · Muk3D
```

## Selected output

- **Xu, R.**, Macciotta, R., Engelbrecht, J. (2026). *Automating InSAR Data Processing for Slow-moving Landslide Detection Using Machine Learning.* GeoQuebec 2026.
- **Xu, R.**, Craplewe, K., Vidal, L., Chen, J., Zhang, Z. (2026). *Constructing a Cross-Lingual Knowledge Graph for Tailings and Mine Waste.* Tailings and Mine Waste 2026.
- **Xu, R.**, Davies, E.G.R., Grover, P. (2026). [*Configuration over Architecture: Deep Learning Models for Daily Streamflow Forecasting in Snowmelt-Dominated Watersheds of Southwestern Alberta.*](https://www.researchgate.net/publication/417857049_Configuration_over_Architecture_Deep_Learning_Models_for_Daily_Streamflow_Forecasting_in_Snowmelt-Dominated_Watersheds_of_Southwestern_Alberta) Published.
- **Xu, R.**, Chen, J., Jeong, C.-G., Liu, F. (2025). *Critical State Line Database and Meta-analysis for Tailings Materials.* Tailings and Mine Waste 2025.
- **Xu, R.**, Morita, L., Khasravian, P., Itani, A. (2025). *Scaled-Down Simulation and Analysis of On-site Robotic Fabrication and Construction.* ISARC 2025.
- Kidanu, R., **Xu, R.**, Davies, E.G.R., Ilich, N. (2025). *Short-Term Streamflow Forecasts Using Machine Learning: ANN, SVR and Feature Analysis.* CSCE 2025.

**Recognition** — Falling Walls Lab Edmonton 2026 finalist (1 of 13) · Amii *AI for Earth*
Program Scholarship · UAlberta Graduate Entrance Scholarship · Dean's Research Award ×3

**Service** — VP Communications, Geotechnical Society of Edmonton · Networking Subcouncil
Chair, ENGGYAC (launched the *ENGGYAC Connect* podcast)

---

<p align="center">
  <a href="https://rayofsunshine98.github.io/">rayofsunshine98.github.io</a> ·
  <a href="mailto:raymond.xu@ualberta.ca">raymond.xu@ualberta.ca</a> ·
  Edmonton, Alberta
</p>
