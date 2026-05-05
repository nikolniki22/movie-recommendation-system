import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import ttk, messagebox

print("Loading data...")
try:
    ratings = pd.read_csv('ratings.csv')
    movies = pd.read_csv('movies.csv')
except FileNotFoundError:
    print("ERROR: The files 'ratings.csv' and 'movies.csv' were not found!")
    exit()

# Create a dictionary to quickly check the genre of each movie
title_to_genres = dict(zip(movies['title'], movies['genres']))

# data processing
print("Processing data and creating the matrix...")
# Merge tables so we can see movie titles instead of just IDs
movie_data = pd.merge(ratings, movies, on='movieId')

# Create a User-Item matrix (Rows: Users, Columns: Titles, Values: Ratings)
user_movie_matrix = movie_data.pivot_table(index='userId', columns='title', values='rating')

# Replace missing ratings (NaN) with 0, meaning the user hasn't watched the movie
user_movie_matrix = user_movie_matrix.fillna(0)

# MODEL SYNTHESIS (COSINE SIMILARITY)
print("Calculating cosine similarity...")
# Calculate the similarity between ALL users
user_similarity_array = cosine_similarity(user_movie_matrix)

# Convert the result into a convenient DataFrame
user_similarity_df = pd.DataFrame(
    user_similarity_array,
    index=user_movie_matrix.index,
    columns=user_movie_matrix.index
)

# RECOMMENDATION ALGORITHM
def get_recommendations(target_user_id, num_recommendations=50):
    """
    Generates movie recommendations based on the most similar user.
    Returns a larger set (50) to allow for genre filtering later.
    """
    # Find the most similar user (index 0 is the user themselves with 1.0 similarity)
    similar_users = user_similarity_df[target_user_id].sort_values(ascending=False)
    most_similar_user_id = similar_users.index[1]

    # Get the movies the "match" watched and rated highly (4 stars or more)
    similar_user_movies = user_movie_matrix.loc[most_similar_user_id]
    similar_user_top_movies = similar_user_movies[similar_user_movies >= 4.0]

    # Get the movies our target user has already watched
    target_user_movies = user_movie_matrix.loc[target_user_id]
    target_user_watched = target_user_movies[target_user_movies > 0].index

    # Filter out movies the target user has already seen
    recommendations = similar_user_top_movies.drop(labels=target_user_watched, errors='ignore')

    return recommendations.sort_values(ascending=False).head(num_recommendations)

# GRAPHICAL USER INTERFACE (GUI)
def generate_gui_recommendations():
    """Takes the input from the GUI and displays the results"""
    try:
        # Get the entered ID
        user_id = int(entry_user_id.get())
        selected_genre = combo_genre.get()

        # Check if it's within the allowed range
        if user_id < 1 or user_id > 610:
            messagebox.showwarning("Warning", "Please enter a number between 1 and 610.")
            return

        # Call our recommendation function
        recs = get_recommendations(target_user_id=user_id, num_recommendations=50)

        # Filter by the selected genre (saving both title and rating)
        final_recommendations = []
        for title, rating in recs.items():
            movie_genres = title_to_genres.get(title, "")

            if selected_genre == "All" or selected_genre in movie_genres:
                final_recommendations.append((title, rating))  # Save as a tuple (Title, Rating)

            # Stop when we collect 5 movies of the desired genre
            if len(final_recommendations) == 5:
                break

        # Format the text for display
        result_text = f"🍿 Top 5 Movies for User {user_id}:\n"
        if selected_genre != "All":
            result_text += f"(Filtered by genre: {selected_genre})\n"
        result_text += "-" * 40 + "\n"

        if final_recommendations:
            for title, rating in final_recommendations:
                # Display both the title and the expected rating
                result_text += f"⭐ {title} (Rating: {rating:.1f})\n"
        else:
            result_text += "The matched user hasn't highly rated any movies in this genre."

        # Update the label in the window
        label_result.config(text=result_text)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")


# Creating the Visual Elements
print("Starting the graphical interface...")
root = tk.Tk()
root.title("Movie Recommendation System (Collaborative Filtering)")
root.geometry("480x450")  # Window size
root.configure(bg="#f0f0f0")

# Main Title
tk.Label(root, text="🎬 Movie Recommender", font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=10)

# User ID Input
tk.Label(root, text="1. Enter User ID (1-610):", font=("Arial", 11), bg="#f0f0f0").pack(pady=2)
entry_user_id = tk.Entry(root, font=("Arial", 14), width=10, justify="center")
entry_user_id.pack(pady=5)

# Genre Dropdown
tk.Label(root, text="2. Select Genre (Optional):", font=("Arial", 11), bg="#f0f0f0").pack(pady=2)
genres_list = ["All", "Action", "Comedy", "Drama", "Sci-Fi", "Romance", "Thriller", "Horror", "Animation"]
combo_genre = ttk.Combobox(root, values=genres_list, font=("Arial", 12), state="readonly", width=15)
combo_genre.current(0)  # Set "All" as default
combo_genre.pack(pady=5)

# Action Button
btn = tk.Button(root, text="Show Recommended Movies", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white",
                command=generate_gui_recommendations)
btn.pack(pady=15)

# Result Label (where the movies will be displayed)
label_result = tk.Label(root, text="", font=("Arial", 11), bg="#f0f0f0", justify="left")
label_result.pack(pady=10)

# Start the GUI event loop
root.mainloop()