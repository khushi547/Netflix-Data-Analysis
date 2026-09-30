import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# ---------------------------------------------------------
# Page Configuration & Styling
# ---------------------------------------------------------
st.set_page_config(
    page_title="Netflix Data Analysis & Interactive Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Netflix Dark Aesthetic
st.markdown("""
    <style>
    .main {
        background-color: #141414;
        color: #FFFFFF;
    }
    .stAppHeader {
        background-color: #141414;
    }
    .metric-card {
        background-color: #1F1F1F;
        border-left: 5px solid #E50914;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .metric-title {
        color: #AAAAAA;
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
    }
    .metric-value {
        color: #E50914;
        font-size: 28px;
        font-weight: 700;
    }
    .stSelectbox label, .stSlider label {
        color: #E50914 !important;
        font-weight: bold;
    }
    h1, h2, h3 {
        color: #FFFFFF !important;
    }
    .netflix-red {
        color: #E50914;
    }
    </style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Data Loading & Cleaning Function
# ---------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("netflix_titles.csv")
    
    # Impute missing values
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Unknown')
    df['country'] = df['country'].fillna('Unknown')
    df['rating'] = df['rating'].fillna('TV-MA')
    
    # Parse date_added
    df['date_added'] = df['date_added'].str.strip()
    df['date_added_clean'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added_clean'].dt.year
    
    # Duration extraction
    df['duration_num'] = df['duration'].str.extract('(\\d+)').astype(float)
    df['movie_duration'] = np.where(df['type'] == 'Movie', df['duration_num'], np.nan)
    df['tv_seasons'] = np.where(df['type'] == 'TV Show', df['duration_num'], np.nan)
    
    return df

df = load_data()

# ---------------------------------------------------------
# Header & Intro Section
# ---------------------------------------------------------
st.title("🎬 Netflix Movies & TV Shows Analytics Dashboard")
st.markdown("An interactive exploratory dashboard analyzing **8,807 Netflix titles** (2008–2021). Filter and explore content trends, global production, and ratings.")

# ---------------------------------------------------------
# Sidebar Filters
# ---------------------------------------------------------
st.sidebar.header("🔍 Dashboard Filters")

# Content Type Filter
type_options = ["All"] + list(df['type'].unique())
selected_type = st.sidebar.selectbox("Content Type", type_options)

# Year Range Slider
min_year = int(df['release_year'].min())
max_year = int(df['release_year'].max())
selected_years = st.sidebar.slider("Release Year Range", min_year, max_year, (2000, max_year))

# Country Filter
all_countries = sorted(list(set(df['country'].str.split(', ').explode())))
selected_country = st.sidebar.selectbox("Country of Origin", ["All"] + all_countries)

# Genre Filter
all_genres = sorted(list(set(df['listed_in'].str.split(',').explode().str.strip())))
selected_genre = st.sidebar.selectbox("Genre / Category", ["All"] + all_genres)

# Rating Filter
all_ratings = sorted(list(df['rating'].unique()))
selected_rating = st.sidebar.selectbox("Age Rating", ["All"] + all_ratings)

# Apply Filters
filtered_df = df.copy()

if selected_type != "All":
    filtered_df = filtered_df[filtered_df['type'] == selected_type]

filtered_df = filtered_df[
    (filtered_df['release_year'] >= selected_years[0]) & 
    (filtered_df['release_year'] <= selected_years[1])
]

if selected_country != "All":
    filtered_df = filtered_df[filtered_df['country'].str.contains(selected_country, na=False)]

if selected_genre != "All":
    filtered_df = filtered_df[filtered_df['listed_in'].str.contains(selected_genre, na=False)]

if selected_rating != "All":
    filtered_df = filtered_df[filtered_df['rating'] == selected_rating]

# ---------------------------------------------------------
# Key Performance Indicators (KPI Cards)
# ---------------------------------------------------------
st.markdown("---")
kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

total_titles = len(filtered_df)
movie_count = len(filtered_df[filtered_df['type'] == 'Movie'])
tv_count = len(filtered_df[filtered_df['type'] == 'TV Show'])
top_country = filtered_df[filtered_df['country'] != 'Unknown']['country'].mode()[0] if not filtered_df.empty else "N/A"
top_rating = filtered_df['rating'].mode()[0] if not filtered_df.empty else "N/A"

with kpi1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Total Titles</div>
            <div class="metric-value">{total_titles:,}</div>
        </div>
    """, unsafe_allow_html=True)

with kpi2:
    pct_m = (movie_count/total_titles*100) if total_titles > 0 else 0
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Movies</div>
            <div class="metric-value">{movie_count:,} <span style="font-size:16px; color:#AAA">({pct_m:.1f}%)</span></div>
        </div>
    """, unsafe_allow_html=True)

with kpi3:
    pct_tv = (tv_count/total_titles*100) if total_titles > 0 else 0
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">TV Shows</div>
            <div class="metric-value">{tv_count:,} <span style="font-size:16px; color:#AAA">({pct_tv:.1f}%)</span></div>
        </div>
    """, unsafe_allow_html=True)

with kpi4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Top Country</div>
            <div class="metric-value" style="font-size:22px; margin-top:5px;">{top_country}</div>
        </div>
    """, unsafe_allow_html=True)

with kpi5:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Most Common Rating</div>
            <div class="metric-value">{top_rating}</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ---------------------------------------------------------
# Visualizations Section
# ---------------------------------------------------------
if filtered_df.empty:
    st.warning("⚠️ No titles match your filter criteria. Try adjusting the filters in the sidebar.")
else:
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Movies vs. TV Shows Ratio")
        type_counts = filtered_df['type'].value_counts().reset_index()
        type_counts.columns = ['Type', 'Count']
        fig_pie = px.pie(
            type_counts, values='Count', names='Type',
            hole=0.4,
            color='Type',
            color_discrete_map={'Movie': '#E50914', 'TV Show': '#221F1F'}
        )
        fig_pie.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="white"))
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        st.subheader("📈 Catalog Growth Over Added Years")
        added_year_df = filtered_df.dropna(subset=['year_added']).groupby(['year_added', 'type']).size().reset_index(name='Count')
        fig_line = px.line(
            added_year_df, x='year_added', y='Count', color='type',
            markers=True,
            color_discrete_map={'Movie': '#E50914', 'TV Show': '#B81D24'}
        )
        fig_line.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="white"),
            xaxis_title="Year Added", yaxis_title="Number of Titles Added"
        )
        st.plotly_chart(fig_line, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("🌍 Top 10 Content Producing Countries")
        countries_exploded = filtered_df[filtered_df['country'] != 'Unknown']['country'].str.split(', ').explode()
        top_c = countries_exploded.value_counts().head(10).reset_index()
        top_c.columns = ['Country', 'Titles']
        fig_country = px.bar(
            top_c, x='Titles', y='Country', orientation='h',
            color='Titles', color_continuous_scale='Reds'
        )
        fig_country.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="white"),
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_country, use_container_width=True)

    with col4:
        st.subheader("🎭 Top 10 Genres / Categories")
        genres_exploded = filtered_df['listed_in'].str.split(',').explode().str.strip()
        top_g = genres_exploded.value_counts().head(10).reset_index()
        top_g.columns = ['Genre', 'Count']
        fig_genre = px.bar(
            top_g, x='Count', y='Genre', orientation='h',
            color='Count', color_continuous_scale='Reds'
        )
        fig_genre.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font=dict(color="white"),
            yaxis=dict(autorange="reversed")
        )
        st.plotly_chart(fig_genre, use_container_width=True)

    # ---------------------------------------------------------
    # Search & Data Table Section
    # ---------------------------------------------------------
    st.markdown("---")
    st.subheader("🔎 Search & Explore Netflix Library")
    
    search_query = st.text_input("Search by Title, Director, or Cast:")
    if search_query:
        display_df = filtered_df[
            filtered_df['title'].str.contains(search_query, case=False, na=False) |
            filtered_df['director'].str.contains(search_query, case=False, na=False) |
            filtered_df['cast'].str.contains(search_query, case=False, na=False)
        ]
    else:
        display_df = filtered_df

    st.write(f"Showing **{len(display_df):,}** matching titles:")
    st.dataframe(
        display_df[['title', 'type', 'director', 'country', 'release_year', 'rating', 'duration', 'listed_in']],
        use_container_width=True,
        hide_index=True
    )
