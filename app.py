import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

from langchain_core.messages import HumanMessage

from utils.llm import llm
from utils.prompts import PROMPT

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="AI SQL Data Analyst",
    layout="wide"
)

# -----------------------------------
# TITLE
# -----------------------------------
st.title("AI SQL Data Analyst Agent")

st.markdown(
    "Ask business questions in natural language using AI."
)

# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------
conn = sqlite3.connect(
    "database/sales.db",
    check_same_thread=False
)

# -----------------------------------
# LOAD DATA
# -----------------------------------
df = pd.read_sql_query(
    "SELECT * FROM sales",
    conn
)

# -----------------------------------
# SIDEBAR
# -----------------------------------
st.sidebar.title("Dashboard Controls")

st.sidebar.subheader("Example Questions")

examples = [
    "Top 5 customers by sales",
    "Monthly sales trend",
    "Top countries by sales",
    "Year wise revenue",
    "Top product lines",
    "Which country has highest sales?",
    "Show top customers",
]

for q in examples:
    st.sidebar.write(f"• {q}")

# -----------------------------------
# QUERY HISTORY
# -----------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------------
# KPI SECTION
# -----------------------------------
st.subheader("Business KPIs")

col1, col2, col3, col4 = st.columns(4)

total_sales = round(df['sales'].sum(), 2)
total_orders = len(df)

top_country = df.groupby(
    'country'
)['sales'].sum().idxmax()

avg_sales = round(
    df['sales'].mean(),
    2
)

col1.metric(
    "Total Sales",
    f"${total_sales}"
)

col2.metric(
    "Total Orders",
    total_orders
)

col3.metric(
    "Top Country",
    top_country
)

col4.metric(
    "Average Sales",
    f"${avg_sales}"
)

# -----------------------------------
# FILTER SECTION
# -----------------------------------
st.subheader("Filters")

countries = st.multiselect(
    "Select Countries",
    options=df['country'].unique(),
    default=df['country'].unique()
)

filtered_df = df[
    df['country'].isin(countries)
]

# -----------------------------------
# DASHBOARD VISUALS
# -----------------------------------
st.subheader("Sales Dashboard")

# Monthly Sales
monthly_sales = filtered_df.groupby(
    'month_id'
)['sales'].sum().reset_index()

fig1 = px.line(
    monthly_sales,
    x='month_id',
    y='sales',
    markers=True,
    title='Monthly Sales Trend'
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# Country Sales
country_sales = filtered_df.groupby(
    'country'
)['sales'].sum().reset_index()

fig2 = px.bar(
    country_sales,
    x='country',
    y='sales',
    title='Country Wise Sales'
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Product Line Distribution
product_sales = filtered_df.groupby(
    'productline'
)['sales'].sum().reset_index()

fig3 = px.pie(
    product_sales,
    names='productline',
    values='sales',
    title='Product Line Distribution'
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# -----------------------------------
# AI SQL ASSISTANT
# -----------------------------------
st.subheader("AI SQL Assistant")

question = st.text_input(
    "Ask your business question:"
)

if question:

    # Store history
    st.session_state.history.append(question)

    with st.spinner("Generating SQL Query..."):

        final_prompt = PROMPT + question

        # FIXED invoke()
        response = llm.invoke(
            [HumanMessage(content=final_prompt)]
        )

        sql_query = response.content.strip()

    # Show SQL
    st.subheader("Generated SQL Query")

    st.code(
        sql_query,
        language="sql"
    )

    try:

        # Execute SQL
        result = pd.read_sql_query(
            sql_query,
            conn
        )

        # Results
        st.subheader("Query Results")

        st.dataframe(
            result,
            use_container_width=True
        )

        # -----------------------------------
        # DOWNLOAD BUTTON
        # -----------------------------------
        csv = result.to_csv(
            index=False
        )

        st.download_button(
            label="Download Results CSV",
            data=csv,
            file_name="results.csv",
            mime="text/csv"
        )

        # -----------------------------------
        # AUTO VISUALIZATION
        # -----------------------------------
        numeric_cols = result.select_dtypes(
            include=['number']
        ).columns

        if len(result.columns) >= 2 and len(numeric_cols) > 0:

            x_col = result.columns[0]
            y_col = numeric_cols[0]

            st.subheader("AI Generated Visualization")

            fig = px.bar(
                result,
                x=x_col,
                y=y_col,
                title="Business Analysis"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # -----------------------------------
        # AI INSIGHTS
        # -----------------------------------
        st.subheader("AI Business Insights")

        insight_prompt = f"""
        Analyze this business data:

        {result.head(10).to_string()}

        Give 3 short business insights.
        """

        insights = llm.invoke(
            [HumanMessage(content=insight_prompt)]
        )

        st.write(insights.content)

    except Exception as e:

        st.error(
            f"Error executing SQL query: {str(e)}"
        )

# -----------------------------------
# QUERY HISTORY
# -----------------------------------
st.sidebar.subheader("Query History")

for item in st.session_state.history[::-1]:
    st.sidebar.write(f"• {item}")