# CodeAlpha - Unemployment Analysis with Python

## Objective
Analyze unemployment trends in India, with a focus on the impact of Covid-19.

## Dataset
Unemployment in India dataset (Region-wise monthly data, 740 records).

## Approach
1. Data cleaning (stripped whitespace, parsed dates, handled missing values)
2. Trend visualization over time, nationally and by state
3. Statistical t-test comparing pre-Covid vs Covid-period unemployment rates
4. Rural vs urban comparison and monthly seasonality analysis

## Results
- Unemployment rose sharply during Covid-19: pre-Covid average was 9.51%, compared to 17.77% during March–Dec 2020 — confirmed statistically significant (t-test, p < 0.001)
- Urban areas saw higher average unemployment (13.17%) than rural areas (10.32%)
- Most affected states: Tripura, Haryana, Jharkhand, Bihar, Himachal Pradesh
- Least affected states: Meghalaya, Odisha, Assam

## Policy Insight
The sharp, statistically confirmed spike during the lockdown period suggests targeted economic relief (wage support, MSME credit) should prioritize the hardest-hit states identified above, with particular attention to urban unemployment given it rose more than rural unemployment.

## Tech used
Python, Pandas, Matplotlib, Seaborn, SciPy

## How to run
pip install -r requirements.txt
python unemployment_analysis.py