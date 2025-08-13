# Manufacturing Performance Analysis — Data Story

**Email:** 24f3004935@ds.study.iitm.ac.in

This pull request provides a data-driven narrative on the decline in equipment efficiency and outlines an action plan to reach the **industry benchmark of 90** through a **predictive maintenance program**.

## Dataset (2024 Quarterly Efficiency)
- Q1: 75.67  
- Q2: 72.79  
- Q3: 75.54  
- Q4: 78.81  
- **Average:** **75.7** ✅

**Industry Target:** 90

---

## Key Findings
1. **Sustained underperformance:** The average efficiency (**75.7**) is **14.3 points below** the target (90).  
2. **Volatility with recovery in Q4:** A dip in Q2 (72.79) followed by gradual improvement by Q4 (78.81).  
3. **Cost pressure linkage:** Persistent gap aligns with reported **downtime** and **maintenance cost** increases.

## Business Implications
- **Revenue at risk:** Lower throughput and late orders reduce billable output and customer satisfaction.  
- **Rising maintenance costs:** Reactive fixes drive overtime labor, rush parts, and unplanned stoppages.  
- **Asset health degradation:** Mean time between failures (MTBF) is likely trending down, increasing risk of critical failures.

## Recommendations — Predictive Maintenance Program
1. **Instrument assets** with sensors for vibration, temperature, current draw, lubrication particulate counts.  
2. **Data pipeline & features:** Aggregate by asset/shift; compute rolling z-scores, change-points, and remaining useful life (RUL) proxies.  
3. **Modeling:** Start with anomaly detection (Isolation Forest / STL residuals) → move to supervised RUL once labels accumulate.  
4. **Planning & scheduling:** Trigger **condition-based work orders**; align maintenance windows with low-demand shifts.  
5. **KPI stack:** Track **OEE**, **MTBF**, **MTTR**, **schedule compliance**, **spare lead time**, and **downtime avoided**.  
6. **Pilot → scale:** Pilot on top-5 critical assets for 8–12 weeks; roll out site-wide based on ROI.

> With these steps, closing the **14.3-point gap** is feasible over 2–3 quarters via reduced unplanned downtime and optimized parts usage.

---

## Files in this PR
- `analysis.py` — Python script to compute the average and create the trend vs benchmark chart  
- `efficiency_trend.png` — Exported visualization used in this data story

## How to reproduce
```bash
pip install matplotlib
python analysis.py
# outputs: efficiency_trend.png
```

## Evidence of LLM Assistance
This work was produced with LLM code generation assistance (ChatGPT). Commit messages in this PR include a note such as:  
> "feat: add analysis (generated with ChatGPT)"
