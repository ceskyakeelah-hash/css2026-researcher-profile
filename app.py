import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Researcher Profile | Cesky Nengudza",
    page_icon="📊",
    layout="centered"
)

# Header
st.title("Cesky Fhulufhelo Nengudza")
st.subheader("Applied Mathematics • Data Analytics • Research")

# Profile overview (6-line paragraph)
st.write(
    """
    I am an applied mathematics researcher with a strong interest in data analytics
    and quantitative modelling. My work focuses on extracting meaningful insights
    from complex datasets using statistical and computational techniques. I am
    particularly interested in applying data science methods to social challenges,
    where evidence-based analysis can support informed decision-making. Through
    regression analysis, numerical methods, and exploratory data analysis, I aim
    to bridge theoretical mathematics with real-world applications.
    """
)

st.divider()

# Research Focus
st.header("🔬 Research Focus")
st.markdown("""
- Data-driven decision making  
- Statistical modelling and inference  
- Machine learning for social and economic data  
- Numerical methods for scientific problems  
- Applied analytics with real-world datasets  
""")

# Interactive chart: Research focus emphasis
focus_data = pd.DataFrame({
    "Area": [
        "Data Analytics",
        "Statistical Modelling",
        "Machine Learning",
        "Numerical Methods",
        "Social Impact Analytics"
    ],
    "Emphasis Level": [5, 4, 3, 4, 5]
})

st.subheader("Research Focus Emphasis")
st.bar_chart(focus_data.set_index("Area"))

st.divider()

# Academic Background
st.header("🎓 Academic Background")
st.markdown("""
**Bachelor of Science in Applied Mathematics**  
Walter Sisulu University  

Key academic areas:
- Linear Regression and Multivariate Distributions  
- Numerical Analysis and Differential Equations  
- Time Series and Stochastic Processes  
- Machine Learning Fundamentals  
""")

st.divider()

# Research & Projects
st.header("📈 Research & Selected Work")
st.markdown("""
**Crime Data Analytics and Gender-Based Violence (GBV)**  
- Analysed crime-related datasets to identify patterns and trends  
- Applied multiple linear regression techniques to real-world data  
- Focused on analytical insights to support data-informed interventions  

**Computational Mathematics Projects**
- Finite difference methods for partial differential equations  
- Numerical solutions for heat, Laplace, and wave equations  
""")

st.divider()

# Skills with interactive sliders
st.header("🛠 Technical Skills (Self-Assessed)")

python_level = st.slider("Python", 0, 5, 4)
r_level = st.slider("R", 0, 5, 4)
cpp_level = st.slider("C++", 0, 5, 3)
java_level = st.slider("Java", 0, 5, 3)
stats_level = st.slider("Statistical Modelling", 0, 5, 5)

skills_df = pd.DataFrame({
    "Skill": ["Python", "R", "C++", "Java", "Statistical Modelling"],
    "Proficiency": [
        python_level,
        r_level,
        cpp_level,
        java_level,
        stats_level
    ]
})

st.subheader("Skills Proficiency Overview")
st.line_chart(skills_df.set_index("Skill"))

st.divider()

# Datasets section
st.header("🗂 Datasets Used")

st.write(
    """
    The datasets used in my work typically consist of structured numerical data
    suitable for regression analysis, exploratory data analysis, and statistical
    modelling. Below is an illustrative example representing the type of data
    analysed in crime and social impact research.
    """
)

data = {
    "Year": [2019, 2020, 2021, 2022, 2023],
    "Reported_Cases": [12000, 13500, 14800, 16000, 17200],
    "Interventions": [15, 18, 22, 26, 30]
}

df = pd.DataFrame(data)

st.subheader("Sample Crime Analytics Dataset (Illustrative)")
st.dataframe(df)
st.line_chart(df.set_index("Year"))

st.divider()

# Professional Interests
st.header("🌍 Professional Interests")
st.markdown("""
- Applied mathematics and data science research  
- Data analytics for social impact  
- Quantitative modelling and evidence-based analysis  
""")

st.divider()

# Contact
st.header("📬 Contact")
st.markdown("""
📧 Email: ceskyakeelah@gmail.com  
📍 South Africa  
""")

st.caption("© 2026 | Researcher Profile – Cesky Fhulufhelo Nengudza")
