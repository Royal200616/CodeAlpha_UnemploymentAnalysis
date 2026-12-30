# unemployment_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# ---------- 1. Load & clean ----------
df = pd.read_csv("Unemployment_in_India.csv")
df.columns = [c.strip() for c in df.columns]
df = df.dropna()

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df["Month"] = df["Date"].dt.month
df["Year"] = df["Date"].dt.year

print(df.head())
print("\nShape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# ---------- 2. National trend ----------
plt.figure(figsize=(12, 6))
national_trend = df.groupby("Date")["Estimated Unemployment Rate (%)"].mean()
national_trend.plot()
plt.title("National Average Unemployment Rate Over Time")
plt.ylabel("Unemployment Rate (%)")
plt.axvline(pd.Timestamp("2020-03-25"), color="red", linestyle="--", label="Lockdown Start")
plt.legend()
plt.tight_layout()
plt.savefig("outputs/national_trend.png")
plt.close()

# ---------- 3. Statistically test the Covid impact (not just averages) ----------
pre_covid = df[df["Date"] < "2020-03-01"]["Estimated Unemployment Rate (%)"]
covid_period = df[(df["Date"] >= "2020-03-01") & (df["Date"] <= "2020-12-31")]["Estimated Unemployment Rate (%)"]

t_stat, p_value = stats.ttest_ind(pre_covid, covid_period, equal_var=False)
print(f"\nPre-Covid mean: {pre_covid.mean():.2f}%  |  Covid-period mean: {covid_period.mean():.2f}%")
print(f"T-test: t={t_stat:.2f}, p-value={p_value:.6f}")
print("=> Statistically significant increase" if p_value < 0.05 else "=> Not statistically significant")

# ---------- 4. Rural vs Urban comparison (if the 'Area' column exists) ----------
if "Area" in df.columns:
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df, x="Date", y="Estimated Unemployment Rate (%)", hue="Area")
    plt.title("Rural vs Urban Unemployment Rate Over Time")
    plt.tight_layout()
    plt.savefig("outputs/rural_vs_urban.png")
    plt.close()

    print("\nRural vs Urban average:\n", df.groupby("Area")["Estimated Unemployment Rate (%)"].mean())

# ---------- 5. State-wise ranking ----------
state_avg = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean().sort_values(ascending=False)
plt.figure(figsize=(10, 8))
state_avg.plot(kind="barh", color="orange")
plt.title("Average Unemployment Rate by State")
plt.xlabel("Unemployment Rate (%)")
plt.tight_layout()
plt.savefig("outputs/statewise_unemployment.png")
plt.close()

print("\nTop 5 most affected states:\n", state_avg.head())
print("\nTop 5 least affected states:\n", state_avg.tail())

# ---------- 6. Seasonality ----------
monthly_avg = df.groupby("Month")["Estimated Unemployment Rate (%)"].mean()
plt.figure(figsize=(8, 5))
monthly_avg.plot(kind="line", marker="o")
plt.title("Average Unemployment Rate by Month (Seasonal Pattern)")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.tight_layout()
plt.savefig("outputs/seasonal_pattern.png")
plt.close()

# ---------- 7. Correlation between unemployment and labour participation (if column exists) ----------
if "Estimated Labour Participation Rate (%)" in df.columns:
    corr = df["Estimated Unemployment Rate (%)"].corr(df["Estimated Labour Participation Rate (%)"])
    print(f"\nCorrelation between unemployment and labour participation rate: {corr:.2f}")