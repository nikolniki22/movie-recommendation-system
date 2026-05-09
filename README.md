Movie Recommendation System using Collaborative Filtering

#Overview
This project is a movie recommendation system based on **Collaborative Filtering**. The main goal of the system is to analyze user preferences and suggest highly personalized movies. 

Similar algorithms are the core of streaming giants like Netflix and Amazon because they:
- Improve the overall user experience.
- Increase platform engagement and retention.
- Reduce content search time, solving the "information overload" problem.

#Dataset
The project utilizes the widely popular [MovieLens Dataset](https://grouplens.org/datasets/movielens/) (ml-latest-small).
- **Features:** The dataset includes `userId`, `movieId`, `rating` (on a scale from 1 to 5), and `timestamp`.
- **Preprocessing:** The raw data is cleaned, merged with movie genres, and transformed into a sparse *User-Item matrix* (Pivot Table) to prepare it for mathematical analysis.

#Technology Stack
- Language: Python 
- Data manipulation & Math: `pandas`, `numpy`
- Machine Learning: `scikit-learn` (for Cosine Similarity calculations)
- GUI (Graphical User Interface):`tkinter` (Standard Python GUI library)

#Algorithm & Logic
The system implements User-Based Memory-Based Collaborative Filtering. 
The core philosophy is: Users who agreed on movies in the past will likely agree in the future.

1. Similarity Calculation: The system calculates the mathematical distance between users using Cosine Similarity.
2. Nearest Neighbor: It finds the "taste twin" (the most similar user) to the target user.
3. Post-Filtering: The algorithm extracts the top-rated movies from the "twin" and applies a post-filtering technique, allowing the target user to filter the final recommendations by a specific genre (e.g., Sci-Fi, Comedy).

#How to Run the Project
1. Clone this repository to your local machine.
2. Ensure you have the required datasets (`movies.csv` and `ratings.csv`) in the root directory.
3. Install the required libraries:
   ```bash
   pip install pandas scikit-learn
4.Run the Python script:
python script.py
A graphical window will appear. Enter a User ID (between 1 and 610), select an optional genre, and click the button to get your Top 5 movie recommendations!

#Results
The model successfully identifies behavioral patterns and generates a highly personalized "Top 5 Recommended Movies" list. The interactive GUI allows users to seamlessly test different user profiles and genre combinations without modifying the source code.
