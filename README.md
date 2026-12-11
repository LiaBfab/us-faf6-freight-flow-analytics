**# 🚚 FAF6 U.S. Freight Flow \& Operations Analytics Dashboard (Python \& Streamlit)**



**An end-to-end freight and supply chain analytics solution transforming 1.92 million U.S. Department of Transportation shipping records ($24.77 trillion across 19.63 billion short tons) into audited operational insights, corridor intelligence, and an interactive web dashboard using Google NotebookLM, Jupyter Notebook, Python, Plotly, Streamlit, and GitHub.**



**## 📖 Project Overview**



**National freight networks move billions of tons of essential commodities every year, yet raw government shipping ledgers rarely reveal how physical bulk capacity and economic value density diverge across modes, commodities, and regional gateways.**



**This project demonstrates an end-to-end Python analytics and dashboard engineering workflow, combining source-grounded framework research in Google NotebookLM, reproducible data auditing and exploratory analysis in Jupyter Notebook (Pandas, NumPy, Matplotlib, Seaborn), and interactive visualization in Plotly and Streamlit to analyze the U.S. DOT Freight Analysis Framework Version 6 (FAF6.0) across 1,921,887 validated 2022 freight records.**



**The interactive Streamlit dashboard consists of four integrated tabs:**

**- \*\*Trade \& Modes:\*\* National volume distribution across Domestic, Import, and Export flows alongside a toggleable Volume vs. Value breakdown across all 8 domestic transportation modes**

**- \*\*Commodities:\*\* Side-by-side Top N rankings by weight (Billion Short Tons) vs. value (Trillion USD) and a log-scale Volume vs. Value bubble chart sized by Value Density ($/Ton)**

**- \*\*Regions \& Corridors:\*\* Top N origin and destination hubs across all 134 domestic FAF zones and a ranked table of true inter-regional freight corridors (excluding intra-zone self-loops)**

**- \*\*International Trade:\*\* Value-ranked breakdown of U.S. import origins and export destinations across all 8 foreign world regions**



**## 🎯 Business Objective**



**Design an interactive freight operations analytics workflow and web dashboard that enables supply chain planners, analysts, and infrastructure stakeholders to monitor:**

**- Total national freight weight (short tons) and economic value (constant 2022 USD) across Domestic, Import, and Export flows**

**- Physical bulk volume vs. high-value economic density ($/Ton) across 42 SCTG2 commodity categories**

**- Modal reliance across trucking, pipelines, rail, water, air cargo, and multimodal networks**

**- Geographic concentration across 134 U.S. domestic FAF zones and top inter-regional freight corridors**

**- International trade partner dependency across 8 global regions**

**- Data-integrity safeguards (structural null logic, verified $0-value waste shipments, and lookup validation)**



**while translating active filter selections into real-time KPIs and actionable infrastructure and risk-mitigation recommendations.**



**## 🌐 Explore the Interactive Dashboard**



**You can interact with the live application directly via Streamlit Community Cloud:**



**\*\*\[Launch Live Streamlit Dashboard](https://us-faf6-freight-flow-analytics.streamlit.app)\*\*** 



**Static high-resolution analytical charts, the reproducible Jupyter Notebook, and plain-English project documentation are also included in this repository for quick review.**



**\*\*Note:\*\* Use the live Streamlit Community Cloud link to open the \*\*Filter Freight Flows\*\* popover button, toggle Trade Types and Domestic Transportation Modes with clickable pills, adjust Top N rankings, and explore all four interactive Plotly tabs directly in your browser; no local Python installation required.**



**## 📂 Data Source**



**- \*\*Dataset:\*\* U.S. Department of Transportation, Bureau of Transportation Statistics: Freight Analysis Framework Version 6 (`FAF6.0.csv` and `FAF6\_Metadata.xlsx`)**

**- \*\*Scope:\*\***

&#x20; **- \*\*Full Dataset:\*\* 1,921,887 records across 11 columns (\~161 MB raw CSV)**

&#x20; **- \*\*Reporting Period:\*\* Full-Year 2022 benchmark snapshot (constant 2022 USD and thousands of short tons)**

&#x20; **- \*\*Geographic \& Classification Coverage:\*\* 134 domestic FAF zones, 8 foreign world regions, 42 SCTG2 commodity groups, 8 domestic transportation modes, and 3 trade types (Domestic, Import, Export)**

&#x20; **- \*\*Zero-Value Exception Population:\*\* 356 records representing 53.4 million short tons with `$0` commercial value, audited and confirmed as SCTG2 code `41` (\*Waste and scrap\*)**



**## ❓ Business Questions Answered**



**The analysis and dashboard were built around operational investigation rather than static reporting.**



**\*\*National Demand \& Trade Balance\*\***

**- What is the 2022 national baseline for U.S. freight weight, total dollar value, and average value density?**

**- How do Domestic, Import, and Export flows compare in physical tonnage versus economic value?**



**\*\*Commodities \& Value Density\*\***

**- Which commodities drive physical bulk tonnage versus high-value economic commerce?**

**- How much overlap exists between the heaviest goods and the most valuable goods moving across the network?**



**\*\*Transportation Modes \& Highway Reliance\*\***

**- How dependent is the U.S. freight network on trucking compared to pipeline, rail, water, air, and multimodal shipping?**

**- Which transportation modes carry the highest economic value per ton?**



**\*\*Regional Hubs, Corridors \& International Partners\*\***

**- Which U.S. regions anchor outbound and inbound physical tonnage versus outbound economic value?**

**- Once local intra-regional trips are separated out, which inter-regional corridors carry the heaviest volume and highest value?**

**- Which foreign world regions dominate U.S. import value, import physical weight, and export demand?**



**## 📊 Dashboard Features**



**\*\*Executive KPIs (Dynamically Recalculated on Filter Change)\*\***

**- \*\*Total Freight Volume:\*\* 19.63B Tons**

**- \*\*Total Freight Value:\*\* $24.77T**

**- \*\*Avg Value Density:\*\* $1,262 / Ton (jumps to $79,364 / Ton when isolating Air freight)**

**- \*\*Active Commodities:\*\* 42 / 42**



**\*\*Interactive Controls (Widescreen Popover Filter Panel)\*\***

**- \*\*Trade Type:\*\* Multi-select clickable `st.pills` (Domestic, Export, Import)**

**- \*\*Domestic Transportation Mode:\*\* Wrapped multi-select `st.pills` with shortened display labels via `format\_func` (Air, Multimodal, No Domestic Mode, Other, Pipeline, Rail, Truck, Water)**

**- \*\*Quick Reset Controls:\*\* One-click \*\*Select all\*\* button for transportation modes and \*\*Reset all filters\*\* button powered by `st.session\_state`**

**- \*\*Top N Items Slider:\*\* Dynamically adjusts Top 5 to Top 20 chart rankings across tabs**



**\*\*Visualizations \& Dynamic Intelligence\*\***

**- \*\*Widescreen Full-Canvas Layout:\*\* Moving filters out of the sidebar into a top-right `st.popover` button maximizes chart readability across all four tabs.**

**- \*\*Interactive Metric Switching:\*\* In-tab radio control switches the Domestic Mode chart between Volume (Billion Tons) and Value (Trillion USD) with adaptive color scales.**

**- \*\*Log-Scale Value Density Explorer:\*\* Interactive Plotly bubble scatter plots all active commodities by tonnage vs. value on logarithmic axes with hover tooltips and bubble sizing by `$/Ton`.**

**- \*\*Automatic Cache Refresh:\*\* File-modification caching (`os.path.getmtime`) ensures the dashboard updates automatically whenever summary CSVs are re-exported from Jupyter Notebook.**



**## 🛠 Technical Stack**



**| Tool | Purpose |**

**| :--- | :--- |**

**| \*\*Google NotebookLM\*\* | Source-grounded research across 7 official FHWA/BTS documents (User Guide, Metadata, Zone IDs, FAQs); generated data definitions, verification checklists, and project guide synthesis |**

**| \*\*Jupyter Notebook (Anaconda)\*\* | Selected over Google Colab as the local Python environment (`analytics` env) for fast 161 MB CSV I/O, data auditing, exploratory analysis, static charts, and summary table exports |**

**| \*\*Python (Pandas, NumPy, OpenPyXL)\*\* | Raw CSV ingestion, structural null verification, zero-value anomaly auditing, Excel metadata validation, categorical typing, aggregation, and KPI engineering |**

**| \*\*Matplotlib \& Seaborn\*\* | High-resolution static analytical charts comparing weight vs. value across commodities, modes, regions, and international trade partners |**

**| \*\*Plotly Express\*\* | Interactive bar charts, log-scale bubble scatter plots, and dynamic hover tooltips inside the web application |**

**| \*\*Streamlit (v1.68.0) \& Community Cloud\*\* | Widescreen interactive 4-tab dashboard (`app.py`) with `st.popover`, `st.pills`, `st.session\_state`, and permanent public cloud hosting |**

**| \*\*Git \& GitHub\*\* | Version control, `.gitignore` exclusion of the 161 MB raw dataset, clean dependency management (`requirements.txt`), and public portfolio presentation |**



**## 🗂 Data Architecture \& Pre-Aggregated Layer**



**Instead of forcing the web app to load the 161 MB raw CSV on every user interaction, the project separates heavy data engineering from lightweight dashboard serving:**



**\*\*Raw Source Layer (Local Only, Excluded via `.gitignore`)\*\***

**- `data/data\_raw/FAF6.0/FAF6.0.csv`: Primary shipment-level benchmark table (1,921,887 rows x 11 columns)**

**- `data/data\_raw/FAF6.0/FAF6\_Metadata.xlsx`: Official 5-tab translation dictionary for domestic zones, foreign regions, SCTG2 commodities, modes, and trade types**



**\*\*Pre-Aggregated Dashboard Layer (`outputs/tables/`)\*\***

**- `freight\_cube.csv`: Cross-filterable summary cube (`trade\_type\_name x dms\_mode\_name x commodity\_name`, under 100 KB) powering all live KPIs and Tabs 1 and 2**

**- `origin\_regions\_summary.csv` \& `destination\_regions\_summary.csv`: Aggregated tonnage and value across all 134 domestic FAF zones**

**- `top50\_interregional\_corridors.csv`: Filtered cross-regional origin-destination arteries (`dms\_orig != dms\_dest`)**

**- `import\_partners\_summary.csv` \& `export\_partners\_summary.csv`: International trade summaries across all 8 foreign world regions**



**## 🧹 Data Quality Assessment**



**Before generating charts or exporting dashboard tables, `FAF6.0.csv` was audited in Jupyter Notebook against the NotebookLM verification checklist.**



**\*\*Findings\*\***

**- \*\*Structural Missingness Verified:\*\* Null values in foreign origin (`fr\_orig`), foreign destination (`fr\_dest`), and international mode (`fr\_inmode`, `fr\_outmode`) aligned 100% with `trade\_type` (Domestic vs. Import vs. Export). Retaining these records preserved 88.07% of U.S. freight tonnage.**

**- \*\*356 Zero-Value Shipments Audited:\*\* All 356 rows with `value\_2022 == 0` belonged to SCTG2 code `41` (\*Waste and scrap\*), representing 53.4 million short tons of real physical movement with no commercial sale price. They were intentionally retained to keep physical tonnage exact.**

**- \*\*Validated Lookup Integrity \& Code Typing:\*\* All 5 metadata tabs passed uniqueness checks with 0 duplicate keys and 0 unmapped codes. Identifier columns were preserved as string/categorical types to protect leading zeros and prevent accidental numeric aggregation.**

**- \*\*Constant vs. Nominal Dollar Separation:\*\* All monetary analysis was standardized on constant 2022 dollars (`value\_2022`) to avoid conflating dollar bases.**

**- \*\*Intra-Regional Self-Loop Separation:\*\* All Top 10 raw origin-destination pairs were local trips starting and ending within the same metro zone (such as \*Los Angeles to Los Angeles\*), prompting explicit separation of inter-regional corridors (`dms\_orig != dms\_dest`).**



**## ⚠ Challenges \& Solutions**



**\*\*Challenge 1: Raw Dataset Size \& GitHub File Limits\*\***

**`FAF6.0.csv` (\~161 MB) exceeds GitHub's 100 MB file limit and would make live Streamlit Cloud filtering sluggish if reloaded repeatedly.**

**- \*\*Solution:\*\* Built a clean aggregation step at the end of `FAF6\_Freight\_Analytics.ipynb` that exports 6 lightweight summary CSVs to `outputs/tables/` (collapsing 1.92M rows into an exact < 100 KB `freight\_cube.csv`), while excluding `data/data\_raw/` via `.gitignore`.**



**\*\*Challenge 2: Cluttered Filter Sidebar \& Clipped Mode Labels\*\***

**Streamlit's default left sidebar squeezed chart widths, and verbose DOT mode strings (such as \*Truck (include customer pick-up)\*) created bulky, clipped red multiselect tags.**

**- \*\*Solution:\*\* Replaced the sidebar with a top-right `st.popover` button ("Filter Freight Flows") using wrapped `st.pills` toggles and a `format\_func` display dictionary (keeping underlying filter values exact). Added `st.session\_state` \*\*Select all\*\* and \*\*Reset all filters\*\* callbacks, and removed an unnecessary "Clear" button that previously triggered jarring empty-state warnings.**



**\*\*Challenge 3: Local vs. Cloud Environment Stability\*\***

**Handling a 161 MB file in Google Colab introduced repeated Drive-mount overhead and session timeouts, while exporting Anaconda environments with `pip freeze` generates Windows-specific paths that fail on Linux cloud servers.**

**- \*\*Solution:\*\* Standardized development in local Jupyter Notebook inside a dedicated Anaconda `analytics` environment and authored a minimal, cross-platform `requirements.txt` for smooth Streamlit Community Cloud deployment.**



**\*\*Challenge 4: Local Trips Masking National Corridors\*\***

**Ranking raw origin-destination pairs surfaced exclusively intra-zone deliveries rather than cross-regional freight arteries.**

**- \*\*Solution:\*\* Filtered out self-loops (`dms\_orig != dms\_dest`) for corridor analysis, exposing true national bulk feeders and high-value inter-regional routes.**



**## 📈 Key Findings \& Recommendations**



**\*\*1. National Baseline \& The $1.05T International Value Gap\*\***

**- \*\*Finding:\*\* U.S. freight totaled \*\*19.63B short tons\*\* and \*\*$24.77T\*\* in 2022 ($1,262/ton average). Domestic freight drove 88.07% of tonnage (17.29B tons) and 79.05% of value ($19.58T). Imports (1.19B tons; $3.12T) carried \*\*2.3x the value density\*\* of domestic flows ($2,622/ton vs. $1,132/ton), creating a $1.05T freight value deficit against Exports (1.15B tons; $2.07T) despite nearly identical physical weight.**

**- \*\*Recommendation:\*\* Evaluate international port investments by dollar-at-risk and dwell sensitivity rather than raw tonnage alone, since inbound international cargo carries disproportionately higher economic exposure per ton.**



**\*\*2. America's Two Supply Chains (Commodity Divergence)\*\***

**- \*\*Finding:\*\* There is \*\*zero overlap\*\* between the Top 5 commodities by weight and the Top 5 by value, and only 3 commodities overlap across the Top 10 (\*Gasoline\*, \*Natural gas \& fossil products\*, \*Other foodstuffs\*). \*Natural gas \& fossil products\* (3.08B tons) and \*Gravel\* (2.25B tons at \~$13.55/ton) dominate weight, whereas \*Electronics\* ($2.48T at $16,410/ton) and \*Pharmaceuticals\* ($1.66T on just 0.22% of weight at $38,292/ton) dominate value.**

**- \*\*Recommendation:\*\* Separate capital planning into two distinct tracks: heavy throughput capacity for bulk energy and construction aggregates versus speed, cold-chain integrity, and schedule reliability for high-value electronics and healthcare goods.**



**\*\*3. Highway Dependence vs. High-Value Modes\*\***

**- \*\*Finding:\*\* \*Trucking\* carries \*\*62.15% of all tonnage\*\* (12.20B tons) and \*\*70.79% of all value\*\* ($17.53T). \*Pipeline\* (19.03%) and \*Rail\* (9.31%) anchor bulk weight, while \*Multiple modes \& mail\* ranks #2 in value ($3.20T / 12.93%) and \*Air\* moves \*\*$695.3B\*\* (2.81% of value) on just \*\*0.04% of weight\*\* ($79,364/ton).**

**- \*\*Recommendation:\*\* Reduce over-reliance on highway corridors by shifting medium- and long-haul inter-regional shipments toward rail and multimodal networks, buffering operations against driver shortages, fuel volatility, and highway bottlenecks.**



**\*\*4. Regional Hub Divergence (Gulf Coast Bulk vs. West Coast Value)\*\***

**- \*\*Finding:\*\* Only 4 of the Top 10 origin regions overlap between weight and value. Texas and Gulf Coast hubs anchor physical volume (\*Rest of TX\* at 863.6M tons outbound; \*Houston TX\* at 902.9M tons inbound), whereas \*Los Angeles CA\* leads outbound economic value (\*\*$1.79T / 7.23%\*\*).**

**- \*\*Recommendation:\*\* Tailor regional resilience plans to hub profiles: fortify Gulf Coast energy and pipeline infrastructure against severe weather while prioritizing container terminal velocity and drayage efficiency in Southern California.**



**\*\*5. Critical Inter-Regional Corridors\*\***

**- \*\*Finding:\*\* Separating local deliveries revealed that bulk tonnage concentrates along Gulf Coast energy feeders (\*Rest of TX -> Houston TX\* at 150.0M tons; \*Rest of TX -> Corpus Christi TX\* at 120.1M tons), while the highest-value Top 10 inter-regional corridor connects \*Los Angeles -> San Francisco\* (\*\*$128.6B\*\*).**

**- \*\*Recommendation:\*\* Focus bulk corridor maintenance on Texas feeder infrastructure and prioritize congestion mitigation and multimodal alternatives along California's coastal economic artery.**



**\*\*6. International Trade Partner Concentration\*\***

**- \*\*Finding:\*\* \*Eastern Asia\* leads U.S. import value (\*\*$862.4B / 27.63%\*\*), \*Canada\* leads import physical tonnage (\*\*460.9M tons / 38.72%\*\*), and \*Europe\* ranks #1 for U.S. export value (\*\*$447.4B / 21.65%\*\*). \*Electronics\*, \*Motorized vehicles\*, \*Machinery\*, and \*Crude petroleum\* rank in the Top 4 for both imports and exports.**

**- \*\*Recommendation:\*\* Build dual-sourcing and port-rerouting contingencies around Eastern Asia supply lines for high-value electronics and manufacturing components, alongside cross-border rail and pipeline continuity plans with Canada.**



**## 📌 Methodological Limitations**



**- \*\*Single-Year Snapshot:\*\* This initial FAF6.0 release covers 2022 annual totals only, excluding seasonal spikes and multi-year trends.**

**- \*\*No Live Congestion or Delay Telemetry:\*\* FAF6 estimates annual tonnage and constant-dollar value, not transit times, highway congestion, or port dwell times.**

**- \*\*No Ton-Miles (`tmiles`):\*\* Distance-weighted metrics are omitted from this base DOT release and were not fabricated.**

**- \*\*Gateway Attribution:\*\* For international flows, `dms\_orig` on imports reflects the U.S. zone of entry and `dms\_dest` on exports reflects the U.S. zone of exit.**



**## 📂 Repository Structure**



**```text**

**FAF6\_Freight\_Analytics\_Project\_Python**

**│**

**├── README.md**

**├── app.py**

**├── requirements.txt**

**├── .gitignore**

**│**

**├── notebooks**

**│   └── FAF6\_Freight\_Analytics.ipynb**

**│**

**├── outputs**

**│   ├── \*.png**

**│   └── tables**

**│       ├── freight\_cube.csv**

**│       ├── origin\_regions\_summary.csv**

**│       ├── destination\_regions\_summary.csv**

**│       ├── top50\_interregional\_corridors.csv**

**│       ├── import\_partners\_summary.csv**

**│       └── export\_partners\_summary.csv**

**│**

**├── documentation**

**│   └── FAF6\_Freight\_Analytics\_Simple\_Guide.pdf**


**│**   

**│**

**└── data**

&#x20;   **└── data\_raw/  (local-only raw FAF6.0 files; excluded via .gitignore)**

**```**



**---**

**# 👩‍💻 About the Author**



**\*\*Ijeoma Lorretta, Anya\*\***



**Operations \& Data Analyst**



**I enjoy transforming operational data into meaningful insights that support better business decisions. My interests include logistics analytics, supply chain performance, business intelligence, and dashboard design.**



**\*\*Connect with me:\*\***



**\* \*\*LinkedIn:\*\* https://www.linkedin.com/in/ijeoma-lorretta-anya**

**\* \*\*GitHub:\*\* https://github.com/LiaBfab**



**---**



**# ⭐ If you found this project useful...**



**If you found this project interesting or helpful, consider giving the repository a \*\*⭐ Star\*\* or connecting with me on LinkedIn.**

