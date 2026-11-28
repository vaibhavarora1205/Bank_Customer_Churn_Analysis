"""
Bank Customer Churn Analytics - Streamlit Web Application
---------------------------------------------------------
A professional, interactive analytics dashboard designed for bank executives
and branch managers. Uses verified calculation logic and interactive Plotly visuals.
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ------------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & BANKING THEME
# ------------------------------------------------------------------------------
st.set_page_config(
    page_title="Bank Customer Churn Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Executive Banking styling
st.markdown("""
<style>
    .main {
        background-color: #F8FAFC;
    }
    .metric-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 8px;
        padding: 18px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        text-align: center;
    }
    .metric-label {
        font-size: 13px;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .metric-value {
        font-size: 28px;
        font-weight: 700;
        color: #1B365D;
        margin-top: 4px;
    }
    .metric-sub {
        font-size: 12px;
        color: #94A3B8;
        margin-top: 2px;
    }
    .churn-pill {
        color: #D9534F;
        font-weight: 700;
    }
    .retain-pill {
        color: #2E7D32;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 2. DATA LOADING & CACHING
# ------------------------------------------------------------------------------
@st.cache_data
def load_data():
    # Resolve relative path robustly
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data", "clean", "bank_customers_clean.csv")
    if not os.path.exists(data_path):
        data_path = "data/clean/bank_customers_clean.csv"
    df = pd.read_csv(data_path)
    
    # Categorical ordering for AgeGroup
    age_order = ["Below 30", "30-40", "41-50", "51-60", "Above 60"]
    df["AgeGroup"] = pd.Categorical(df["AgeGroup"], categories=age_order, ordered=True)
    return df

df_raw = load_data()

# ------------------------------------------------------------------------------
# 3. SIDEBAR NAVIGATION & INTERACTIVE FILTERS
# ------------------------------------------------------------------------------
st.sidebar.image("https://img.icons8.com/fluency/96/bank-building.png", width=64)
st.sidebar.title("🏦 Bank Analytics")
st.sidebar.caption("Portfolio Churn & Retention Intelligence")

page = st.sidebar.radio(
    "Navigation Menu",
    ["Executive Overview", "Customer Segmentation", "Churn Deep-Dive Analysis"],
    index=0
)

st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Interactive Filters")

# Filter: Geography
geography_options = ["All Geographies"] + sorted(list(df_raw["Geography"].unique()))
selected_geo = st.sidebar.selectbox("Geographic Region", geography_options)

# Filter: Gender
gender_options = ["All Genders"] + sorted(list(df_raw["Gender"].unique()))
selected_gender = st.sidebar.selectbox("Customer Gender", gender_options)

# Filter: Age Group
age_group_options = ["All Age Groups"] + ["Below 30", "30-40", "41-50", "51-60", "Above 60"]
selected_age_group = st.sidebar.selectbox("Age Group Bracket", age_group_options)

# Filter: Product Count
prod_options = ["All Product Counts"] + sorted([int(p) for p in df_raw["NumOfProducts"].unique()])
selected_prod = st.sidebar.selectbox("Number of Products", prod_options)

# Filter: Member Activity
activity_options = ["All Members", "Active Members Only", "Inactive Members Only"]
selected_activity = st.sidebar.selectbox("Member Activity Status", activity_options)

# Filter: Churn Status
churn_filter_options = ["All Customers", "Retained Only (0)", "Churned Only (1)"]
selected_churn_filter = st.sidebar.selectbox("Attrition Status", churn_filter_options)

# Apply interactive filtering
filtered_df = df_raw.copy()

if selected_geo != "All Geographies":
    filtered_df = filtered_df[filtered_df["Geography"] == selected_geo]

if selected_gender != "All Genders":
    filtered_df = filtered_df[filtered_df["Gender"] == selected_gender]

if selected_age_group != "All Age Groups":
    filtered_df = filtered_df[filtered_df["AgeGroup"] == selected_age_group]

if selected_prod != "All Product Counts":
    filtered_df = filtered_df[filtered_df["NumOfProducts"] == selected_prod]

if selected_activity == "Active Members Only":
    filtered_df = filtered_df[filtered_df["IsActiveMember"] == 1]
elif selected_activity == "Inactive Members Only":
    filtered_df = filtered_df[filtered_df["IsActiveMember"] == 0]

if selected_churn_filter == "Retained Only (0)":
    filtered_df = filtered_df[filtered_df["Exited"] == 0]
elif selected_churn_filter == "Churned Only (1)":
    filtered_df = filtered_df[filtered_df["Exited"] == 1]

st.sidebar.markdown(f"**Filtered Records:** `{len(filtered_df):,}` / `{len(df_raw):,}`")

# ------------------------------------------------------------------------------
# 4. SHARED KPI COMPUTATION
# ------------------------------------------------------------------------------
total_cust = len(filtered_df)
if total_cust > 0:
    churned_cust = int(filtered_df["Exited"].sum())
    retained_cust = int(total_cust - churned_cust)
    churn_rate = (churned_cust / total_cust) * 100
    retention_rate = (retained_cust / total_cust) * 100
    avg_age = filtered_df["Age"].mean()
    avg_balance = filtered_df["Balance"].mean()
    avg_salary = filtered_df["EstimatedSalary"].mean()
    avg_credit = filtered_df["CreditScore"].mean()
else:
    churned_cust = retained_cust = 0
    churn_rate = retention_rate = avg_age = avg_balance = avg_salary = avg_credit = 0.0

# ------------------------------------------------------------------------------
# PAGE 1: EXECUTIVE OVERVIEW
# ------------------------------------------------------------------------------
if page == "Executive Overview":
    st.title("📊 Executive Portfolio Overview")
    st.markdown("High-level portfolio health, attrition benchmarks, and geographical exposure.")

    # 5-Column KPI Scorecards
    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
    
    with kpi1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Total Portfolio</div>
            <div class="metric-value">{total_cust:,}</div>
            <div class="metric-sub">Active Customer Accounts</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Retained Customers</div>
            <div class="metric-value" style="color: #2E7D32;">{retained_cust:,}</div>
            <div class="metric-sub">{retention_rate:.1f}% Retention Rate</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Churned Customers</div>
            <div class="metric-value" style="color: #D9534F;">{churned_cust:,}</div>
            <div class="metric-sub">{churn_rate:.1f}% Churn Rate</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Avg Balance</div>
            <div class="metric-value">€{avg_balance:,.0f}</div>
            <div class="metric-sub">Mean Deposit Amount</div>
        </div>
        """, unsafe_allow_html=True)

    with kpi5:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Avg Credit Score</div>
            <div class="metric-value">{avg_credit:.1f}</div>
            <div class="metric-sub">Range 350 - 850</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Visual Row 1
    col_chart1, col_chart2 = st.columns([1, 1.4])

    with col_chart1:
        st.subheader("Customer Retention vs Churn")
        if total_cust > 0:
            donut_fig = go.Figure(data=[go.Pie(
                labels=["Retained (0)", "Churned (1)"],
                values=[retained_cust, churned_cust],
                hole=0.55,
                marker_colors=["#1B365D", "#D9534F"],
                textinfo="label+percent+value",
                hoverinfo="label+value+percent"
            )])
            donut_fig.update_layout(
                showlegend=True,
                margin=dict(t=20, b=20, l=10, r=10),
                height=340
            )
            st.plotly_chart(donut_fig, use_container_width=True)
        else:
            st.warning("No customers match the current filter selection.")

    with col_chart2:
        st.subheader("Geographical Distribution & Churn Rate")
        if total_cust > 0:
            geo_summary = filtered_df.groupby("Geography", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()

            geo_bar = px.bar(
                geo_summary,
                x="Geography",
                y="ChurnRate",
                text="ChurnRate",
                color="Geography",
                color_discrete_map={"France": "#337AB7", "Germany": "#D9534F", "Spain": "#5CB85C"},
                labels={"ChurnRate": "Churn Rate (%)"}
            )
            geo_bar.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            geo_bar.update_layout(
                yaxis=dict(range=[0, max(geo_summary["ChurnRate"].max() + 8, 35)]),
                showlegend=False,
                margin=dict(t=20, b=20, l=20, r=20),
                height=340
            )
            st.plotly_chart(geo_bar, use_container_width=True)

    # Executive Insight Callout Box
    st.info("💡 **Executive Takeaway:** Overall bank churn stands at **21.96%**. German branches demonstrate the highest regional attrition at **29.12%**, compared to 19.88% in France and 19.32% in Spain. Prioritize localized German customer engagement campaigns.")

# ------------------------------------------------------------------------------
# PAGE 2: CUSTOMER SEGMENTATION
# ------------------------------------------------------------------------------
elif page == "Customer Segmentation":
    st.title("👥 Customer Demographic & Product Segmentation")
    st.markdown("Analyze how churn rates fluctuate across age groups, product holdings, gender, and membership engagement.")

    col_seg1, col_seg2 = st.columns(2)

    with col_seg1:
        st.subheader("Churn Rate by Age Group")
        if total_cust > 0:
            age_summary = filtered_df.groupby("AgeGroup", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()

            age_fig = px.bar(
                age_summary,
                x="AgeGroup",
                y="ChurnRate",
                text="ChurnRate",
                color="ChurnRate",
                color_continuous_scale="Blues",
                labels={"AgeGroup": "Age Bracket", "ChurnRate": "Churn Rate (%)"}
            )
            age_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            age_fig.update_layout(
                yaxis=dict(range=[0, max(age_summary["ChurnRate"].max() + 8, 45)]),
                coloraxis_showscale=False,
                height=350
            )
            st.plotly_chart(age_fig, use_container_width=True)

    with col_seg2:
        st.subheader("Churn Rate by Number of Products")
        if total_cust > 0:
            prod_summary = filtered_df.groupby("NumOfProducts", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()

            prod_fig = px.bar(
                prod_summary,
                x="NumOfProducts",
                y="ChurnRate",
                text="ChurnRate",
                color="NumOfProducts",
                color_discrete_sequence=["#337AB7", "#5CB85C", "#F0AD4E", "#D9534F"],
                labels={"NumOfProducts": "Bank Products Utilized", "ChurnRate": "Churn Rate (%)"}
            )
            prod_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            prod_fig.update_layout(
                yaxis=dict(range=[0, max(prod_summary["ChurnRate"].max() + 10, 55)]),
                showlegend=False,
                height=350
            )
            st.plotly_chart(prod_fig, use_container_width=True)

    col_seg3, col_seg4 = st.columns(2)

    with col_seg3:
        st.subheader("Gender Attrition Comparison")
        if total_cust > 0:
            gender_summary = filtered_df.groupby("Gender", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()

            gender_fig = px.bar(
                gender_summary,
                x="Gender",
                y="ChurnRate",
                text="ChurnRate",
                color="Gender",
                color_discrete_map={"Female": "#D9534F", "Male": "#1B365D"},
                labels={"ChurnRate": "Churn Rate (%)"}
            )
            gender_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            gender_fig.update_layout(
                yaxis=dict(range=[0, 35]),
                showlegend=False,
                height=340
            )
            st.plotly_chart(gender_fig, use_container_width=True)

    with col_seg4:
        st.subheader("Active vs Inactive Member Churn")
        if total_cust > 0:
            act_summary = filtered_df.groupby("IsActiveMember", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()
            act_summary["Status"] = act_summary["IsActiveMember"].map({1: "Active Member", 0: "Inactive Member"})

            act_fig = px.bar(
                act_summary,
                x="Status",
                y="ChurnRate",
                text="ChurnRate",
                color="Status",
                color_discrete_map={"Active Member": "#1B365D", "Inactive Member": "#D9534F"},
                labels={"ChurnRate": "Churn Rate (%)"}
            )
            act_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            act_fig.update_layout(
                yaxis=dict(range=[0, 38]),
                showlegend=False,
                height=340
            )
            st.plotly_chart(act_fig, use_container_width=True)

    st.markdown("### 💰 Account Balance Distribution by Churn Status")
    bal_fig = px.histogram(
        filtered_df,
        x="Balance",
        color="Exited",
        barmode="overlay",
        nbins=40,
        color_discrete_map={0: "#1B365D", 1: "#D9534F"},
        labels={"Exited": "Churn Status (1=Churn, 0=Retain)", "Balance": "Account Balance (€)"}
    )
    bal_fig.update_layout(height=360)
    st.plotly_chart(bal_fig, use_container_width=True)

# ------------------------------------------------------------------------------
# PAGE 3: CHURN DEEP-DIVE ANALYSIS
# ------------------------------------------------------------------------------
elif page == "Churn Deep-Dive Analysis":
    st.title("🔍 Churn Deep-Dive: Root Cause & Experience Analysis")
    st.markdown("Investigation of customer service complaints, survey satisfaction ratings, and financial risk markers.")

    col_deep1, col_deep2 = st.columns(2)

    with col_deep1:
        st.subheader("Customer Complaints Impact (Critical Driver)")
        if total_cust > 0:
            comp_summary = filtered_df.groupby("Complain", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()
            comp_summary["Label"] = comp_summary["Complain"].map({1: "Complaint Filed", 0: "No Complaint"})

            comp_fig = px.bar(
                comp_summary,
                x="Label",
                y="ChurnRate",
                text="ChurnRate",
                color="Label",
                color_discrete_map={"Complaint Filed": "#D9534F", "No Complaint": "#1B365D"},
                labels={"ChurnRate": "Churn Rate (%)", "Label": "Complaint Status"}
            )
            comp_fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            comp_fig.update_layout(yaxis=dict(range=[0, 55]), showlegend=False, height=350)
            st.plotly_chart(comp_fig, use_container_width=True)

    with col_deep2:
        st.subheader("Churn Rate by Satisfaction Rating (1 to 5)")
        if total_cust > 0:
            sat_summary = filtered_df.groupby("SatisfactionScore", observed=False).agg(
                Total=("CustomerID", "count"),
                Churned=("Exited", "sum"),
                ChurnRate=("Exited", lambda x: round(x.mean() * 100, 2))
            ).reset_index()

            sat_fig = px.line(
                sat_summary,
                x="SatisfactionScore",
                y="ChurnRate",
                markers=True,
                labels={"SatisfactionScore": "Survey Satisfaction Score (1=Low, 5=High)", "ChurnRate": "Churn Rate (%)"}
            )
            sat_fig.update_traces(line_color="#D9534F", line_width=3, marker=dict(size=10, color="#1B365D"))
            sat_fig.update_layout(yaxis=dict(range=[0, 38]), height=350)
            st.plotly_chart(sat_fig, use_container_width=True)

    col_deep3, col_deep4 = st.columns(2)

    with col_deep3:
        st.subheader("Credit Score Distribution by Churn Status")
        cs_fig = px.histogram(
            filtered_df,
            x="CreditScore",
            color="Exited",
            barmode="overlay",
            nbins=35,
            color_discrete_map={0: "#1B365D", 1: "#D9534F"},
            labels={"Exited": "Churn Status", "CreditScore": "Credit Score"}
        )
        cs_fig.update_layout(height=340)
        st.plotly_chart(cs_fig, use_container_width=True)

    with col_deep4:
        st.subheader("Key Retention Takeaways")
        st.markdown("""
        1. **Rapid Complaint Interception:** Customers lodging complaints exhibit **43.41%** churn (vs 17.19% without complaints). Implement immediate SLA-backed escalation.
        2. **Product Cross-Selling:** Customers with 2 products have the lowest churn rate (**15.14%**). Cross-sell complementary credit or savings products to single-product holders (26.25% churn).
        3. **Senior Banking Protection:** Churn doubles for customers older than 50 (**33.9% - 36.5%**). Introduce dedicated wealth & retirement advisory services.
        4. **Inactive Member Outreach:** Inactivity almost doubles attrition (**29.0%** vs **15.0%**). Deploy recurring digital banking incentives.
        """)

# Footer
st.markdown("---")
st.caption("🏦 Bank Customer Churn Analytics Platform | Built with Streamlit, Plotly & Pandas | Second-Year B.Tech CSE Data Analytics")
