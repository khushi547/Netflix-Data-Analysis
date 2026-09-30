# 🎬 Netflix Movies & TV Shows Data Analysis

An end-to-end Exploratory Data Analysis (EDA) and visualization project on the official Netflix titles dataset using Python, Pandas, Seaborn, and Matplotlib.

---

## 📌 Project Overview
Netflix is one of the world's leading media and entertainment streaming platforms. This project performs an in-depth data analysis of Netflix's catalog consisting of **8,807 titles** (movies and TV shows) released up to 2021.

The primary goal of this analysis is to uncover trends, content distribution patterns, global content production hubs, genre popularity, content growth over time, and content rating demographics to derive meaningful business insights.

---

## 📊 Key Insights & Analytical Highlights

1. **Content Type Distribution**:
   - **Movies** dominate the Netflix catalog, comprising **~69.6%** (6,131 titles) of total content.
   - **TV Shows** make up **~30.4%** (2,676 titles).
2. **Growth Over Time**:
   - Exponential growth in content addition occurred between **2015 and 2019**, peaking around 2019.
   - The pace of content addition plateaued slightly in 2020-2021, likely impacted by global production shifts.
3. **Top Content Producing Countries**:
   - **United States** leads as the largest content producer by a wide margin, followed by **India**, **United Kingdom**, **Japan**, and **South Korea**.
   - India focuses predominantly on Movies (~90%+ of Indian content), whereas South Korea and Japan have a significantly higher proportion of TV Shows / Anime series.
4. **Dominant Genres**:
   - Top genres overall: **International Movies**, **Dramas**, **Comedies**, **International TV Shows**, **Documentaries**, and **Action & Adventure**.
5. **Age Rating Demographics**:
   - **TV-MA** (Mature Audiences) is the most frequent rating on Netflix, followed by **TV-14** and **R**, highlighting Netflix's focus on adult and teen demographics.
6. **Movie Durations & TV Show Seasons**:
   - The average duration for movies on Netflix is **~99.6 minutes**.
   - The majority of TV shows on Netflix have only **1 Season** (~67%), reflecting high turnover or single-season docuseries/limited series.

---

## 📁 Repository Structure

```
├── README.md                      # Comprehensive project documentation
├── netflix-data-analysis.ipynb    # Main Jupyter Notebook containing EDA & visualizations
└── netflix_titles.csv            # Netflix dataset (8,807 rows, 12 columns)
```

---

## 🛠️ Dataset Description

The dataset (`netflix_titles.csv`) contains the following columns:

| Column Name | Description |
| :--- | :--- |
| `show_id` | Unique ID for every movie / TV show |
| `type` | Identifier — Movie or TV Show |
| `title` | Title of the movie / TV show |
| `director` | Director of the movie / TV show |
| `cast` | Actors involved in the movie / TV show |
| `country` | Country where the movie / TV show was produced |
| `date_added` | Date the content was added on Netflix |
| `release_year` | Original release year of the movie / TV show |
| `rating` | TV / Movie rating (e.g., TV-MA, PG-13, R) |
| `duration` | Total duration (in minutes for Movies, seasons for TV Shows) |
| `listed_in` | Genres / Categories |
| `description` | Summary description of the title |

---

## 🚀 How to Run the Notebook

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/tiwarikhushi02/Netflix-Data-Analysis.git
   cd Netflix-Data-Analysis
   ```

2. **Install Required Libraries**:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter nbformat
   ```

3. **Launch Jupyter Notebook**:
   ```bash
   jupyter notebook netflix-data-analysis.ipynb
   ```

---

## 🧰 Technologies & Tools Used

- **Language**: Python 3.x
- **Data Manipulation**: Pandas, NumPy
- **Data Visualization**: Seaborn, Matplotlib
- **Environment**: Jupyter Notebook / VS Code

---

## ✍️ Author & Acknowledgments
- Dataset source: Kaggle / Official Netflix Release Dataset
- Maintained & Enhanced by: [tiwarikhushi02](https://github.com/tiwarikhushi02)
