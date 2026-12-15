'''

Inferential Analysis on CT Cannabis Inventory

'''


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


ct_inventory = pd.read_csv('features_copy.csv')

print(ct_inventory.head())

# fixing 'Other'

ct_inventory['product_type'] = ct_inventory['product_type']\
    .replace('Other (Pill, Capsule, Non Smokable Infused Extract, Tincture, Marijuana Infused Topicals, Liquid Marijuana RSO, Marijuana Mix Infused, Lozenge)', 'Other (Extract, Tincture, etc)')

print(ct_inventory['product_type'].unique())


# boxplot to examine price per gram

g = sns.catplot(
    data=ct_inventory,
    kind='box',
    x='year',
    y='price_per_gram'
)

g.fig.suptitle('Price per Gram Distribution by Year', y=1.03)
# no market bifurcation available, dataset limitation
g.set_axis_labels('Year', 'Price per Gram')
g.tick_params(axis='x', rotation=45)
plt.show()

'''

Two sample t test on monthly sales between Adult-Use and Medical

Question: Is the higher Adult-Use volumen statistically significant?

'''

from scipy import stats

# filter into two separate series (groups)

unique_months = ct_inventory.drop_duplicates(subset=['month', 'market'])

group_au = unique_months[unique_months['market'] == 'Adult-Use']['total_sales']
group_med = unique_months[unique_months['market'] == 'Medical']['total_sales']

# run t test 

t_stat, p_value = stats.ttest_ind(group_au, group_med, equal_var=False)

print(f"T-statistic: {t_stat:.4f}")
print(f'P-value: {p_value:.4f}')

# interpret the results at alpha = 0.05

if p_value < 0.05:
    print("Significant difference in monthly sales.")
else:
    print("No significant difference in monthly sales.")
    
    
'''

Pearson correlation plus simple linear regression of sales on ppg

Question: Does the observed price decline have a statistically significant association
with sales volume?

'''
    
    
x = ct_inventory['year']    
y = ct_inventory['market']

# run regression and pearson corr

result = stats.linregress(x, y)

# extract metrics

r_value = result.rvalue # pearson correlation coef, r
p_value = result.pvalue # two sided p value for hypoth test
slope = result.slope # change in sales per $1 increase in price
intercept = result.intercept # predicted sales when price = $0
r_squared = r_value**2 # coefficient of determination, R^2

print(f'Pearson Correlation (r): {r_value:.4f}')
print(f'P-value:                 {p_value:.4e}')
print(f'R-squared (R²):          {r_squared:.4f}')
print(
    f'Regression Equation:     monthly_sales = {slope:.2f} * price_per_gram +'
    f' {intercept:.2f}'
)

# 3. Visualize the relationship and regression line
plt.figure(figsize=(8, 5))
plt.scatter(x, y, color='steelblue', label='Actual Monthly Sales')
plt.plot(
    x, intercept + slope * x, color='crimson', linewidth=2, label='Trendline'
)

plt.title('Market vs. Year')
plt.xlabel('Year')
plt.ylabel('Market')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()


'''

Run the year trend separately by market. It will show:

- a pos slope for au,
- a neg slop for med
- which we know. 

those two results, together with the strong market level t test works

1) au vol is signif higher than med (t = 14.83, p ~= 0)
2) markets are movign in opposite directions over time
3) price has no detectable lin rel with sales (proven by earlier lin reg)

Null Hypotheses


1) year:market_au au slope is the same as the medical slop // rejected
2) adult use slope is zero // fail to reject
3) medical slope is zero // rejected 

Confidence level is 95%
'''

import statsmodels.formula.api as smf


# 1) creating market dummy (au = 1, med = 0)

ct_inventory['market_au'] = (ct_inventory['market'] == 'Adult-Use').astype(int) # int give true AU values = 1, else = 0

# 2) multiple reg: sales ~ year + market + year:market interaction
# (interaction lets the slop differ by market)

model = smf.ols('sales ~ year + market_au + year:market_au',
                data=ct_inventory).fit()

print(model.summary())

# 3. Cleaner interpretation: separate simple regressions by market
print("\n=== Adult-Use only ===")
au = ct_inventory[ct_inventory['market'] == 'Adult-Use']
model_au = smf.ols('sales ~ year', data=au).fit()
print(model_au.summary().tables[1])   # coefficients only

print("\n=== Medical only ===")
med = ct_inventory[ct_inventory['market'] == 'Medical']
model_med = smf.ols('sales ~ year', data=med).fit()
print(model_med.summary().tables[1])

## monthly sales (in millions) vs ppg
sns.scatterplot(data=ct_inventory,
            x='price_per_gram',
            y='sales')
plt.show()