# Satellite-Based-Poverty-Mapping

Predicting poverty distribution in Kenya and other African regions using Sentinel-2 satellite imagery and convolutional neural networks :)

## Project Overview

Traditional methods of measuring poverty through surveys can be expensive and time-consuming. Survey teams may also struggle to reach people in geographically isolated areas with limited access to the internet and other means of communication. 

This project explores the potential of using publicly available satellite imagery and deep learning to estimate poverty rates and improve our understanding of socioeconomic inequality.
The long-term goal is to help nonprofit organizations, charities, and international aid agencies identify and reach underserved communities across Africa.

## Research Question and Motivation

Can convolutional neural networks learn geographical and environmental patterns from satellite imagery to estimate regional poverty rates?

By identifying [geographical features](#feature-engineering) associated with socioeconomic conditions, this research aims to contribute to the development of tools that could help humanitarian organizations identify vulnerable regions and allocate resources accordingly

This project focuses on Kenya as an initial case study, with the potential to expand to other African countries in the future.

## Dataset

The project uses [Sentinel-2 Level-2A satellite imagery](https://registry.opendata.aws/sentinel-2-l2a-cogs/) and official poverty statistics from the [Kenya National Bureau of Statistics](https://www.knbs.or.ke/) (KNBS).


| Dataset | Description |
|---|---|
| [Sentinel-2 Level-2A](https://registry.opendata.aws/sentinel-2-l2a-cogs/) | Multispectral satellite imagery |
| [KNBS](https://www.knbs.or.ke/) | County-level poverty rates |
| [Natural Earth](https://www.naturalearthdata.com/) | Country boundaries |
| [geoBoundaries](https://www.geoboundaries.org/) | County-level administrative boundaries |

## Data Preprocessing

- Geographic grid generation
- Satellite image collection
- Cloud coverage filtering
- Pixel-level cloud masking
- Image cropping and resizing
- Pixel normalization
- Geographic and temporal label matching

## Feature Engineering

Spectral bands were extracted from Sentinel-2 imagery to investigate environmental characteristics that may be associated with socioeconomic conditions.

| Feature | Description |
|---|---|
| NDVI | Vegetation greenness |
| NDBI | Built-up surface characteristics |
| NDWI | Surface water distribution |

These features were explored separately. The current CNN uses
RGB imagery as its input.

## CNN Architecture

The convolutional neural network was constructed from scratch using PyTorch.

Architecture:
- Three convolutional layers
- Batch normalization
- ReLU activation
- Max pooling
- Global average pooling
- Fully connected layers
- Dropout regularization
- Regression output

## Training and Validation

The dataset was divided chronologically.

| Dataset | Years | Images |
|---|---|---:|
| Training | 2019–2020 | 188 |
| Validation | 2021 | 94 |
| Testing | 2022 | 94 |

### Hyperparameters

| Parameter | Value |
|---|---|
| Optimizer | Adam |
| Learning Rate | 0.001 |
| Batch Size | 16 |
| Epochs | 30 |
| Dropout Rate | 0.3 |
| Activation Function | ReLU |
| Loss Function | Mean Squared Error (MSE) |
| Random Seed | 42 |

The model was trained for 30 epochs. Epoch 27 achieved the lowest
validation loss of 0.5610 on standardized poverty rates and was
selected for final evaluation.

## Results

### Model Performance

The model was evaluated using previously unseen 2022 observations
across all 47 Kenyan counties.

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 9.20 percentage points |
| Root Mean Squared Error (RMSE) | 11.30 percentage points |
| R² Score | 0.425 |
| Poverty Category Accuracy | 59.6% |

### Predicted vs. Actual Poverty Distribution

| Predicted Poverty Map | Actual Poverty Map |
|---|---|
| ![Predicted](results/predicted_map.png) | ![Actual](results/actual_map.png) |

Darker regions represent lower poverty rates, while lighter
regions represent higher poverty rates.

### Training and Validation Loss

![Training Loss](results/training_loss.png)

Training loss generally decreased throughout the training process. However, validation loss fluctuated between epochs, indicating inconsistent performance on the validation dataset.

### Confusion Matrix

![Confusion Matrix](results/confusion_matrix.png)

Continuous poverty predictions were divided into three categories for additional evaluation.

| Category | Poverty Rate | Recall |
|---|---|---:|
| Low | Below 30% | 0% |
| Moderate | 30% to below 50% | 84% |
| High | 50% and above | 50% |

The model correctly classified 28 out of 47 counties, achieving a category accuracy of 59.6%.

### Prediction Error Analysis

![Prediction Errors](results/county_errors.png)

The CNN demonstrated a tendency to overestimate poverty in low-poverty counties and underestimate poverty in high-poverty counties.

### Baseline Comparison

The CNN's predictions were compared with a baseline using the previous year's poverty rates.

| Model | MAE (percentage points) | RMSE (percentage points) | R² |
|---|---:|---:|---:|
| CNN | 9.20 | 11.30 | 0.425 |
| Previous Year's Poverty Rate | 2.95 | 3.66 | 0.940 |

The previous year's poverty rates outperformed the CNN across all three regression metrics.

## Limitations

- The training dataset contains only 94 county-year observations
across 47 counties.
- Differences in climate may influence satellite imagery.
- The current CNN was trained only on RGB satellite imagery.
- Poverty is influenced by other factors that cannot be directly observed by satellite imagery.
- The model was evaluated on a single test year.
- Agricultural land can be difficult to distinguish from other areas of vegetation.
- As the [prediction error analysis](#prediction-error-analysis) shows, the model tends to overestimate low poverty rates and underestimate high ones.

## Future Improvements

- Expand geographical coverage to other African countries.
- Increase the number of satellite images per county.
- Incorporate nighttime satellite imagery.
- Combine multiple features for evaluation.
- Test random forests and gradient boosting models such as XGBoost on non-image data.
- Improve prediction accuracy for high-poverty regions.

## References

- [Sentinel-2 Level-2A](https://registry.opendata.aws/sentinel-2-l2a-cogs/)
- [Kenya National Bureau of Statistics](https://www.knbs.or.ke/)
- [Kenya Poverty Report 2022](https://www.knbs.or.ke/reports/kenya-poverty-report-2022/)
- [KNBS Gross County Product 2024](https://www.knbs.or.ke/wp-content/uploads/2025/01/2024-Gross-County-Product.pdf)
- [Natural Earth](https://www.naturalearthdata.com/)
- [geoBoundaries](https://www.geoboundaries.org/)

## Acknowledgements

### Development Environment

This project was developed and edited using [Visual Studio Code](https://code.visualstudio.com/), [Jupyter Notebook](https://jupyter.org/), and [Kaggle Notebooks](https://www.kaggle.com/code).

A complete list of required Python dependencies is available in [requirements.txt](requirements.txt).

### Python and Library Documentation

- [Python](https://docs.python.org/3/)
- [NumPy](https://numpy.org/doc/stable/)
- [Pandas](https://pandas.pydata.org/docs/)
- [Matplotlib](https://matplotlib.org/stable/)
- [PyTorch](https://docs.pytorch.org/docs/stable/)
- [GeoPandas](https://geopandas.org/en/stable/)
- [Rasterio](https://rasterio.readthedocs.io/en/stable/)
- [Shapely](https://shapely.readthedocs.io/en/stable/)
- [Pillow](https://pillow.readthedocs.io/en/stable/)
- [Requests](https://requests.readthedocs.io/en/latest/)
- [tqdm](https://tqdm.github.io/)
- [KaggleHub](https://github.com/Kaggle/kagglehub)
- [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/)

### AI Assistance

[OpenAI Codex](https://openai.com/codex/) was used to assist with data collection, feature engineering, and graphing.
