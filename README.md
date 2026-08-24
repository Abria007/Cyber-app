# 🛡️ CyberWatch — Cyber Attack Visualization Platform

A premium, Pinterest-inspired analytics dashboard with **glassmorphism UI**, masonry grid layout,
and real-time interactive visualizations built with Streamlit + Plotly.

---

## 📁 Project Files

```
cyber_attack_platform/
├── app.py               ← Main Streamlit application
├── cyber_attacks.csv    ← Sample dataset (180 events)
├── requirements.txt     ← Python dependencies
└── README.md
```

---

## ⚡ Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the app

```bash
streamlit run app.py
```

### 3. Open in browser
Streamlit will print a local URL (default: http://localhost:8501). Open it.

---

## 🎨 UI Design — Explained

### Glassmorphism Theme
- **Dark cosmic background** (`#05070f`) with soft radial gradient overlays in cyan, violet, teal
- **Glass cards** — `background: rgba(255,255,255,0.04)` + `backdrop-filter: blur(16px)` + `border: 1px solid rgba(255,255,255,0.10)`
- **Top-line glow accent** on each KPI card using colored `::after` pseudo-elements
- **Hover lift** — cards float up 2–3px with `transform: translateY(-2px)` and brighter glow

### Pinterest Masonry Layout
- `st.columns([1, 1])` and `st.columns([1.2, 0.8])` simulate asymmetric masonry columns
- Cards of varying heights (240px → 340px) naturally create the Pinterest stagger effect
- Full-width cards (timeline, geo map) anchor the layout for visual rhythm

### Typography
- **Space Grotesk** — display + body (modern, geometric, distinctive)
- **JetBrains Mono** — data values, badges, KPI numbers, footer labels

### Color System
| Token | Value | Usage |
|-------|-------|-------|
| `--accent-cyan` | `#63b3ed` | Primary highlight, borders, KPIs |
| `--accent-teal` | `#38d9a9` | Geo badges, positive states |
| `--accent-violet` | `#c084fc` | Secondary highlights, top country |
| `--accent-rose` | `#f87171` | Critical severity, anomalies |
| `--accent-amber` | `#fbbf24` | High severity |

---

## 📊 Visualizations

| Chart | Type | Description |
|-------|------|-------------|
| Attack Timeline | Area + Line | Attacks per day, stacked by type |
| Type Distribution | Donut (Pie) | Share of each attack type |
| Severity Breakdown | Bar | Critical / High / Medium / Low counts |
| Top Countries | Horizontal Bar | Top 10 threat-origin nations |
| World Map | Geo Scatter | Bubble map sized by attack count |
| Day × Hour Heatmap | Density | When attacks happen most |
| Duration vs Bytes | Scatter | Volume & duration by severity |
| Protocol Sunburst | Hierarchical | Protocol → Attack type breakdown |
| Anomaly Detection | Table + Scatter | Z-score flagged events |

---

## 🔬 Anomaly Detection

Uses **Z-score method**:
```
z = (x - mean) / std_dev
```
Events with z > threshold (default 2.5) are flagged as anomalies.
Adjust threshold in the sidebar slider (range 1.0 – 5.0).

---

## 🎛️ Sidebar Filters

- **Attack Type** — multiselect (DDoS, Ransomware, SQL Injection, etc.)
- **Severity** — multiselect (Critical, High, Medium, Low)
- **Date Range** — date pickers (start / end)
- **Anomaly Threshold** — Z-score slider

All charts update reactively when filters change.

---

## 🗂️ Dataset Schema

| Column | Type | Description |
|--------|------|-------------|
| `timestamp` | datetime | When the attack occurred |
| `attack_type` | string | DDoS / Ransomware / SQL Injection / etc. |
| `source_country` | string | Attack origin country |
| `target_country` | string | Attacked country |
| `severity` | string | Critical / High / Medium / Low |
| `protocol` | string | TCP / UDP / HTTP / SSH / FTP / SMTP |
| `port` | int | Target port |
| `bytes_transferred` | int | Data volume in bytes |
| `duration_seconds` | int | Attack duration |
| `anomaly_score` | float | Pre-computed anomaly score |

---

## 💡 Tips

- Use the **Anomaly Threshold slider** to tune sensitivity — lower = more alerts
- Hover any chart element for detailed tooltips
- The geo map bubbles are sized proportional to attack count per country
- All charts support **zoom, pan, and hover** via Plotly interactivity
