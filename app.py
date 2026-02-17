import streamlit as st
import pandas as pd
import plotly.express as px



# --- Page Configuration ---
# defines the title, layout and icon for ocupy the full page width
st.set_page_config(
    page_title="Salary Dashboard of Data Professionals",
    layout="wide",
    page_icon="📊"
)

# --- Load Data ---
df = pd.read_csv("salaries_cleaned.csv")

# --- Data Formatacion ---
# Make the content of dataframe be more suited for a dashboard
df_cleaned = df.dropna() # removing nan data of work_year
df_cleaned = df_cleaned.assign(work_year=df_cleaned['work_year'].astype('int64')) # Convert 'work_year' column to integer type, because year as float doesn't make sense

df['remote_ratio'] = df['remote_ratio'].replace({
    100: 'remote', 
    50: 'semi-remote', 
    0: 'in-person'
}) 

df['experience_level'] = df['experience_level'].replace({
    'SE': 'Senior',
    'EX': 'Executive',
    'MI': 'Mid-level',
    'EN': 'Entry-level'
})

df['employment_type'] = df['employment_type'].replace({
    'FT': 'Full-time',
    'PT': 'Part-time',
    'CT': 'Contract',
    'FL': 'Freelance'
})

df['company_size'] = df['company_size'].replace({
    'S': 'Small',
    'M': 'Medium',
    'L': 'Large'
})

# --- side bar (filter) ---
st.sidebar.header("🔍 Filters")

# year filter
year_options = sorted(df_cleaned['work_year'].unique())
year_selected = st.sidebar.multiselect("Select the Year(s):", year_options, default=year_options)

# experience level filter
experience_options = sorted(df['experience_level'].unique())
experience_selected = st.sidebar.multiselect("Select the Experience Level(s):", experience_options, default=experience_options)

# contract type filter
contract_options = sorted(df['employment_type'].unique())
contract_selected = st.sidebar.multiselect("Select the Contract Type(s):", contract_options, default=contract_options)

# company size filter
company_size_options = sorted(df['company_size'].unique())
company_size_selected = st.sidebar.multiselect("Select the Company Size(s):", company_size_options, default=company_size_options)

# -- Data Filtering ---
# The dataframe is filtered based on the selections made in the sidebar filters
df_filtered = df[
    (df['work_year'].isin(year_selected)) &
    (df['experience_level'].isin(experience_selected)) &
    (df['employment_type'].isin(contract_selected)) &
    (df['company_size'].isin(company_size_selected))
]

# --- Main Page ---
st.title("📊 Salary Dashboard of Data Professionals")
st.markdown("This dashboard presents an analysis of salaries for data professionals based on various filters. Use the sidebar to customize the data displayed.")

# --- Main Metrics (KPIs)---
st.subheader("General Metrics (anual salaries in USD)")

# the if/else estructure checks the filtered dataframe is not empty to avoid errors when calculating metrics
if not df_filtered.empty:
    mean_salary = df_filtered['salary_in_usd'].mean()
    max_salary = df_filtered['salary_in_usd'].max()
    total_jobs = df_filtered.shape[0]
    most_common_job = df_filtered['job_title'].mode()[0]
else:
    mean_salary = 0
    max_salary = 0
    total_jobs = 0
    most_common_job = "N/A"

# each column displays a specific metric, useful for organizing the layout
col1, col2, col3, col4 = st.columns(4)
col1.metric("Average Salary (USD)", f"${mean_salary:,.2f}")
col2.metric("Max Salary (USD)", f"${max_salary:,.2f}")
col3.metric("Total Job Listings", total_jobs)
col4.metric("Most Common Job Title", most_common_job)

st.markdown("---")

# --- visual analisys with Plotly ---
st.subheader("Graphics")

# same separation of columns for better layout
col_graph1, col_graph2 = st.columns(2)

with col_graph1:
    if not df_filtered.empty:
        top_jobs = df_filtered.groupby('job_title')['salary_in_usd'].mean().nlargest(10).reset_index() # top 10 job titles by average salary
        graph_job = px.bar(
            top_jobs,
            x='job_title',
            y='salary_in_usd',
            orientation='h',
            title='Top 10 Job Titles by Average Salary',
            labels={'job_title': 'Job Title', 'salary_in_usd': 'Average Salary (USD)'},            
        )
        graph_job.update_layout(title={'x': 0.1}, yaxis={'categoryorder':'total ascending'}) # the title component makes the title align to the left
        st.plotly_chart(graph_job, use_container_width=True)
    else:   
        st.warning("No data available for the selected filters.")

with col_graph2:
    if not df_filtered.empty:
        graph_hist = px.histogram(
            df_filtered,
            x='salary_in_usd',
            nbins=30,
            title='Salary Distribution',
            labels={'salary_in_usd': 'Salary (USD)', 'count': ""},
        )
        st.plotly_chart(graph_hist, use_container_width=True)
      
    else:
        st.warning("No data available for the selected filters.")

col_graph3, col_graph4 = st.columns(2)

with col_graph3:
    if not df_filtered.empty:
        remote_count = df_filtered['remote_ratio'].value_counts().reset_index()
        remote_count.columns = ['remote Type', 'count']
        graph_pie = px.pie(
            remote_count,
            values='count',
            names='remote Type',
            title='Remote Work Ratio Distribution',
            labels={'remote Type': 'Remote Work Type', 'count': 'Count'},
            hole=0.5
        )
        graph_pie.update_traces(textposition='inside', textinfo='percent+label')
        graph_pie.update_layout(title={'x': 0.1})
        st.plotly_chart(graph_pie, use_container_width=True)
    else:
        st.warning("No data available for the selected filters.")

with col_graph4:
    if not df_filtered.empty:
        df_ds = df_filtered[df_filtered['job_title'] == 'Data Scientist']
        salary_by_country = df_ds.groupby('iso3_country')['salary_in_usd'].mean().reset_index()
        fig_map = px.choropleth(
            salary_by_country,
            locations='iso3_country',
            locationmode='ISO-3',
            color='salary_in_usd',
            color_continuous_scale=px.colors.sequential.Plasma,
            title='Average Salary of Data Scientists by Country',
            labels={'iso3_country': 'Country', 'salary_in_usd': 'Average Salary (USD)'}
        )
        fig_map.update_layout(title={'x': 0.1})
        st.plotly_chart(fig_map, use_container_width=True)
    else:
        st.warning("No data available for the selected filters.")

# --- Detail Data Footer ---
st.subheader("Detailed Data")
st.dataframe(df_filtered.reset_index(drop=True))