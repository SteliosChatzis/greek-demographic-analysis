# Greek Demographic Analysis

An exploratory data science project investigating population changes across Greece's 13 administrative regions between 2011 and 2021, and their relationship with regional economic conditions.

## Research Questions

- Which Greek regions experienced the largest population decline?
- Which regions experienced population growth?
- Is GDP per capita associated with regional population change?
- Which regions deviate most from the general demographic trend?

## Data Sources

- ELSTAT — Population Census 2011 and 2021.
- ELSTAT — Regional GDP per capita.

## Methodology

- Data collection and preprocessing
- Data cleaning and geographical filtering
- Dataset harmonization and integration
- Exploratory Data Analysis (EDA)
- Pearson correlation analysis
- Ordinary Least Squares (OLS) linear regression
- Residual analysis
- Data visualization

## Preliminary Findings

- 11 of the 13 Greek regions experienced population decline.
- South Aegean and Crete experienced population growth.
- A moderate positive correlation (r = 0.455) was observed between GDP per capita in 2011 and population change between 2011 and 2021.
- The linear regression model explains approximately 20.7% of the observed variation in regional population change.

These findings indicate a statistical association, not a causal relationship.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- OpenPyXL
- Git

## Getting Started

Install the required dependencies:

`python -m pip install pandas numpy matplotlib openpyxl`

Run the analysis:

`python main.py`

The census and GDP Excel files must be located in the `data/` directory as `census2021.xlsx` and `gdp.xlsx`.

## Limitations

- The analysis includes only 13 regional observations.
- GDP per capita alone cannot fully explain demographic changes.
- Additional socioeconomic and demographic factors require investigation.

## Project Status

Work in progress.

### Future Improvements

- Integration of additional socioeconomic indicators.
- Analysis of ageing, birth rates and migration.
- Interactive geographical visualizations.
- Further statistical analysis and research documentation.