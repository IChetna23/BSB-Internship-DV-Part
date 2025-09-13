# 📊 Indian Startups Funding & Unicorn Tracker (2025)

This dataset captures key information about Indian startups, their funding stages, investors, and growth journey — including unicorn status.
---

## 🧾 Dataset Description

| Column Name             | Description                                                   
|-------------------------|-------------------------------------------------------------------------
| `ranking`               | Startup's rank based on valuation, funding, or visibility |
| `company`               | Name of the startup |
| `company_link`          | URL to the startup’s profile or official website |
| `company_info`          | Summary of unicorn status, valuation, or funding milestones |
| `round_led_by`          | Names of lead investor(s) for the latest or most notable round |
| `company_background`    | Description of what the startup does / its domain |
| `founded_year`          | The year in which the startup was founded |
| `location`              | City in which the startup is headquartered |
| `country`               | Country of origin (mainly India) |
| `stage`                 | Latest funding stage (e.g. Seed, Series A, B, Unicorn, IPO) |
| `industry`              | Sector or industry (e.g. FinTech, EdTech, HealthTech) |
| `funding_type`          | Type of investment round (Angel, Series A, etc.) |
| `valuation`             | Estimated valuation in USD or INR |
| `unicorn_year`          | Year in which the startup became a unicorn (if applicable) |
| `years_to_unicorn`      | Number of years taken to become a unicorn from founding |
| `funding_amount`        | Amount raised in the most recent round |
| `investor_count`        | Number of investors involved in the funding round |
| `employee_count`        | Approximate number of employees |
| `is_active`             | Whether the startup is still operational (Yes/No) |
---

## 📈 Data Visualizations (Seaborn / Matplotlib)

- **Startup founding trends by year** 
-Startup creation peaked around 2015 
-Histogram shows the frequency of startups founded in each year.
-KDE line gives a smooth estimate of the density (trend).

![found_year](found_year.png)

- **Funding stage distribution** 
-Most startups are in late funding stages, suggesting a concentration of more mature startups 
-Few startups are in very early stages. Series A being low suggests fewer early-stage startups were captured in this dataset.

![funding stage](funding_stage.png)

- **Top startup cities in India**  
-Bangalore leads by a significant margin, followed by Gurgaon and Mumbai

![top cities](top_cities.png)

- **Most frequent lead investors**  
-Tiger Global Management leads by a significant margin, followed by Softbank Vision Fund and Insight Partners

![Top lead investors](Top_lead_investors.png)

- **Years to Unicorn status**  
-most commonly near 10 years to become unicorn

![unicorn years](unicorn_years.png)

- **Stage vs. founded year boxplot**  
-Series C and Late Stage startups tend to be founded in more recent years, indicating a trend of rapid growth and funding in the startup ecosystem.

![stage vs found year](stage_vs_found_year.png)

- **Heatmap of location vs. funding stage**
-Bangalore dominates across all funding stages, especially in later stages like Series C and Late Stage.
-Gurgaon and Mumbai also show strong presence, particularly in Series B and Series C stages.

![location vs funding stage](location_vs_funding_stage.png)
---

