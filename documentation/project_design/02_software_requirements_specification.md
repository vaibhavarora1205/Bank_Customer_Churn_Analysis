# Software Requirements Specification (SRS)

## Project Title: IT Help-Desk Ticket Analysis
**Academic Program:** Second-Year B.Tech CSE | HCL Data Analytics Training  
**Domain:** IT Service Management (ITSM) & Operations Analytics  
**Document Identifier:** SRS-ITSM-01  
**Version:** 1.0  
**Status:** Approved  

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the complete software, functional, non-functional, data, and operational requirements for the **IT Help-Desk Ticket Analysis** project. It serves as the baseline contract and design blueprint for data preprocessing, exploratory data analysis, business intelligence modeling in Microsoft Power BI, and validation.

### 1.2 Document Scope
This project delivers an analytical solution that ingests, cleanses, analyzes, and visualizes enterprise IT support ticket data. Specifically, it encompasses:
- Preprocessing and hygiene audit of raw incident ticket logs (CSV format).
- Exploratory data analysis (EDA) evaluating ticket volume, SLA breaches, resolution durations, and agent workloads.
- Calculation of core service desk KPIs using Python and Power BI DAX expressions.
- Development of a 3-page interactive Power BI dashboard with dynamic multi-dimensional slicers.
- Independent verification via Excel formula reconciliation.

**Out-of-Scope:**
- Live streaming API integration with production ITSM systems (e.g., ServiceNow, Jira Service Desk).
- Automated ticket dispatching or predictive machine learning classification models.
- Transactional end-user ticketing portal interfaces.

### 1.3 Definitions, Acronyms, and Abbreviations
- **ITSM:** Information Technology Service Management.
- **SLA (Service Level Agreement):** The committed timeframe within which an incident or service request must be resolved.
- **CSAT:** Customer Satisfaction score rated by end-users upon ticket resolution (discrete scale 1 to 5).
- **MTTR (Mean Time to Resolution):** Average elapsed duration (in hours) from ticket creation to final resolution.
- **FCR (First-Contact Resolution):** Percentage of tickets resolved on initial interaction without tiered escalation.
- **DAX:** Data Analysis Expressions (analytical formula language in Power BI).
- **EDA:** Exploratory Data Analysis.

### 1.4 References
- ITIL v4 (Information Technology Infrastructure Library) Operational Support Guidelines.
- Microsoft Power BI Desktop & Data Modeling Documentation.
- Python Pandas, NumPy, and OpenXML Standards.

---

## 2. Overall Description

### 2.1 Product Perspective
The solution is a self-contained, file-based business intelligence pipeline. It consumes raw tabular incident exports, executes data sanitization and feature derivation via Python, and feeds a star-like semantic model into Microsoft Power BI for interactive visualization and executive reporting.

```text
┌──────────────────────────┐      ┌──────────────────────────┐      ┌──────────────────────────┐
│   Raw Incident Logs      │ ───▶ │  Python Cleaning Engine  │ ───▶ │  Cleaned Dataset & Audit │
│       (CSV File)         │      │     (Pandas & NumPy)     │      │   (it_tickets_clean.csv) │
└──────────────────────────┘      └──────────────────────────┘      └──────────────────────────┘
                                                                                  │
                                                                                  ▼
┌──────────────────────────┐      ┌──────────────────────────┐      ┌──────────────────────────┐
│   Excel Verification     │ ◀─── │  Power BI BI Data Model  │ ───▶ │  Interactive Dashboard   │
│   (Pivot & Formulas)     │      │   (DAX Measures & Schema)│      │    (3-Page .pbix Report) │
└──────────────────────────┘      └──────────────────────────┘      └──────────────────────────┘
```

### 2.2 User Classes and Characteristics
1. **IT Operations Director / Service Delivery Lead:**
   - *Characteristics:* High-level executive decision-maker.
   - *Needs:* Summary metrics on SLA breach frequency, organizational compliance rates, resource allocation, and departmental ticket loads.
2. **Help-Desk Supervisor / Team Lead:**
   - *Characteristics:* Operational manager monitoring daily queue throughput.
   - *Needs:* Detailed visibility into individual support technician performance, ticket age distribution, priority escalation, and CSAT scores.
3. **Data Analyst / Academic Evaluator:**
   - *Characteristics:* Technically proficient in Python, SQL, and data modeling.
   - *Needs:* Verifiable data pipelines, well-commented source code, reproducible KPIs, and formula validation across Excel and Power BI.

### 2.3 Operating Environment
- **Operating System:** Windows 10 / Windows 11 (64-bit).
- **Software Dependencies:** Python 3.10+ (Pandas, NumPy, Matplotlib, Seaborn).
- **Reporting Clients:** Microsoft Power BI Desktop (current version), Microsoft Excel 2016+.
- **Hardware Footprint:** Minimum 8 GB RAM, 2 GHz multi-core processor, 2 GB free disk storage.

### 2.4 Design and Implementation Constraints
- **File-Based Architecture:** Uses CSV and Excel tabular storage; external database servers (SQL) and cloud APIs are omitted to ensure lightweight portability.
- **No Machine Learning:** The scope is strictly descriptive and diagnostic data analytics; no neural networks or predictive regression models.
- **Portability:** All relative file paths must resolve dynamically to support seamless execution on external grading systems.

### 2.5 Assumptions and Dependencies
- The source dataset contains complete records spanning a continuous 12-month operational window.
- Each incident record is identified by a unique `Ticket_ID`.
- Users have Power BI Desktop installed to review the visual dashboards.

---

## 3. Functional Requirements

Functional requirements are prioritized using the MoSCoW standard (**P1 = High/Must-have**, **P2 = Medium/Should-have**, **P3 = Low/Nice-to-have**):

| Req ID | Functional Requirement Description | Priority |
| :--- | :--- | :---: |
| **FR-01** | The Python data ingestion script shall import raw ticket logs from CSV format, verifying headers, data types, and initial row counts. | **P1** |
| **FR-02** | The system shall identify and remove duplicate records while enforcing strict uniqueness on the `Ticket_ID` primary key. | **P1** |
| **FR-03** | The system shall parse and standardize timestamp strings into ISO-8601 datetime format (`Created_Date`, `Closed_Date`). | **P1** |
| **FR-04** | The system shall validate chronological integrity by ensuring `Closed_Date` $\ge$ `Created_Date` for all resolved incidents. | **P1** |
| **FR-05** | The system shall impute missing values in optional fields (e.g., median imputation for missing `CSAT_Rating`) and log all remediation actions. | **P1** |
| **FR-06** | The system shall compute derived analytical features: `Resolution_Time_Hours` and `Resolution_Speed_Tier` (`<4h`, `4–12h`, `12–24h`, `>24h`). | **P1** |
| **FR-07** | The system shall calculate portfolio-wide KPIs: Total Tickets, SLA Compliance %, Mean Resolution Time, and Average CSAT. | **P1** |
| **FR-08** | The EDA module shall output statistical distribution plots for ticket priority, category volumes, and technician caseloads. | **P2** |
| **FR-09** | The Power BI model shall implement structured DAX measures utilizing `DIVIDE()` to handle divide-by-zero scenarios safely. | **P1** |
| **FR-10** | The Power BI report shall provide **Page 1: Executive Overview** with 5 core KPI cards, status donut charts, and ticket priority bars. | **P1** |
| **FR-11** | The Power BI report shall provide **Page 2: Department & Category Segmentation** tracking volume by business unit (HR, Sales, IT, Finance). | **P1** |
| **FR-12** | The Power BI report shall provide **Page 3: SLA & Agent Performance Deep-Dive** analyzing breach ratios and CSAT distribution per technician. | **P1** |
| **FR-13** | The Power BI report shall include interactive multi-select slicers for `Department`, `Priority`, `Issue_Category`, and `Date Range`. | **P2** |
| **FR-14** | The system shall output an automated data quality audit log (`data_quality_log.csv`) documenting every cleaning step and affected row count. | **P2** |

---

## 4. Non-Functional Requirements (NFRs)

| NFR ID | Quality Category | Specification | Measurement Method & Success Metric |
| :--- | :--- | :--- | :--- |
| **NFR-01** | **Performance** | The Python data preparation script must clean, validate, and write the dataset within acceptable limits. | Execution duration $\le 5.0\text{ seconds}$ measured via Python execution timer on a 5,000-row dataset. |
| **NFR-02** | **Interactivity** | Power BI visuals must update quickly during cross-filtering and slicer selections. | Latency $\le 1.5\text{ seconds}$ per visual refresh measured using Power BI Performance Analyzer. |
| **NFR-03** | **Data Integrity** | Calculations must satisfy conservation rules ($\text{Open} + \text{Closed} = \text{Total Tickets}$). | $0.00\%$ discrepancy between Python aggregations, Excel PivotTables, and Power BI DAX cards. |
| **NFR-04** | **Usability** | Dashboard design must adhere to corporate IT visual standards with clear hierarchy. | Consistent executive navy theme (`#1B365D`), Segoe UI font (min 10pt), high-contrast data labels, zero visual clutter. |
| **NFR-05** | **Maintainability** | Source code must be beginner-friendly, modular, and thoroughly documented. | Static inspection: inline docstrings and comments on every data manipulation function and DAX measure. |
| **NFR-06** | **Reliability** | The data pipeline must process boundary conditions without throwing fatal uncaught exceptions. | 100% pass rate across boundary test cases (negative durations, extreme CSAT, missing timestamps). |

---

## 5. Data Requirements

### 5.1 Tabular Schema Specification
The cleaned analytical dataset (`it_tickets_clean.csv`) conforms to the following schema:

| Column Name | Data Type | Permitted Values / Range | Description |
| :--- | :--- | :--- | :--- |
| `Ticket_ID` | String (Alphanumeric) | `TCK-10001` to `TCK-15000` | Unique primary key identifier for each ticket. |
| `Created_Date` | Datetime | Historical 12-month period | Exact timestamp of ticket submission. |
| `Closed_Date` | Datetime | $\ge\text{Created\_Date}$ | Exact timestamp of ticket resolution and closure. |
| `Department` | String (Categorical) | `IT`, `HR`, `Finance`, `Sales`, `Engineering` | Business unit requesting technical support. |
| `Issue_Category` | String (Categorical) | `Hardware`, `Software`, `Access/VPN`, `Network` | Functional categorization of the issue. |
| `Priority` | String (Categorical) | `Critical`, `High`, `Medium`, `Low` | Urgency rating assigned to the ticket. |
| `Assigned_Agent` | String (Text) | List of certified support technicians | Technician responsible for ticket resolution. |
| `Resolution_Time_Hours` | Float (Numeric) | $0.1\text{ to }168.0\text{ hours}$ | Total elapsed resolution time in decimal hours. |
| `SLA_Status` | String (Binary) | `Met`, `Breached` | Compliance indicator against target resolution window. |
| `CSAT_Rating` | Integer (Discrete) | `1, 2, 3, 4, 5` | User satisfaction score submitted upon resolution. |
| `Status` | String (Categorical) | `Closed`, `Resolved` | Lifecycle status of the ticket. |

### 5.2 Business Integrity Constraints
1. **Chronological Validity:** $\text{Closed\_Date} \ge \text{Created\_Date}$. Records with negative resolution times must be rejected or corrected.
2. **Priority SLA Thresholds:**
   - *Critical:* $\le 4\text{ hours}$
   - *High:* $\le 12\text{ hours}$
   - *Medium:* $\le 24\text{ hours}$
   - *Low:* $\le 48\text{ hours}$
   - Any ticket exceeding its threshold must have `SLA_Status = 'Breached'`.
3. **Rating Boundaries:** $\text{CSAT\_Rating} \in \{1, 2, 3, 4, 5\}$.

---

## 6. Acceptance Criteria

The project deliverables will be formally approved when all of the following verifiable conditions are met:

1. **Pipeline Execution:** The data cleaning script executes without error and generates `it_tickets_clean.csv` and `data_quality_log.csv`.
2. **Zero Defect Data Hygiene:**
   - 100% unique primary keys (`Ticket_ID`).
   - Zero missing values across all required analytical columns.
   - Zero chronological inversions or out-of-range ratings.
3. **Cross-Platform Reconciliation:** Total ticket count, SLA breach rate, and average resolution time match exactly ($100\%$ numerical equivalence) across Python, Power BI, and Excel.
4. **Dashboard Completeness:**
   - Power BI report (`.pbix`) contains all 3 fully designed pages: Executive Overview, Segmentation, and SLA Deep-Dive.
   - Slicers interactively filter all cards and visuals without throwing DAX calculation errors.
5. **Documentation Delivery:** The approved Synopsis, this Software Requirements Specification (SRS), the clean Data Dictionary, and the final presentation deck are stored in the project repository.
