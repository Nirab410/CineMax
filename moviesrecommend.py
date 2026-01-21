import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import os

# Download necessary NLTK data
print("Checking required library files...")
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')

def run_recommendation_system():
    # 1. Load Data
    file_path = 'movies.csv' # Ensure movies.csv is in the same folder
    
    if not os.path.exists(file_path):
        print(f"\nError: '{file_path}' not found!")
        print("Please place the movies.csv file in the same directory as this script.")
        return

    print("Loading dataset, please wait...")
    movies = pd.read_csv(file_path)

    # Selecting relevant columns
    required_columns = ['title', 'genres', 'keywords', 'cast', 'directors', 'original_language', 'writers', 'overview']
    movies = movies[required_columns]

    # Cleanup
    movies.dropna(inplace=True)
    movies.drop_duplicates(inplace=True)

    # Taking first 10,000 movies for performance
    data = movies.head(10000).copy()
    data.reset_index(drop=True, inplace=True)

    # Create tags
    data['tags'] = data['genres'] + " " + data['keywords'] + " " + data['cast'] + " " + \
                   data['directors'] + " " + data['original_language'] + " " + \
                   data['writers'] + " " + data['overview']

    # Text preprocessing
    stop_words = set(stopwords.words('english'))

    def preprocessText(text):
        text = str(text).lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        tokens = word_tokenize(text)
        filtered_tokens = [w for w in tokens if w not in stop_words]
        return " ".join(filtered_tokens)

    print("Processing movie data (this may take 30-40 seconds)...")
    data['tags'] = data['tags'].apply(preprocessText)

    # 2. Vectorization (TF-IDF)
    tfidf = TfidfVectorizer(max_features=5000)
    tfidf_matrix = tfidf.fit_transform(data['tags'])
    similarity = cosine_similarity(tfidf_matrix, tfidf_matrix)

    # 3. Recommendation logic
    def get_recommendations(movie_name):
        movie_index_list = data[data['title'].str.lower() == movie_name.lower()].index
        
        if len(movie_index_list) == 0:
            return [], False

        movie_index = movie_index_list[0]
        similarity_score = list(enumerate(similarity[movie_index]))
        similarity_score = sorted(similarity_score, key=lambda x: x[1], reverse=True)
        
        # Get top 10 similar movies (excluding itself)
        recommend_movies = []
        for i in similarity_score[1:11]:
            recommend_movies.append(data.iloc[i[0]]['title'])
            
        return recommend_movies, True

    # 4. Interactive Menu
    print("\n" + "="*50)
    print("SYSTEM READY! You can now search for movies.")
    print("="*50)

    while True:
        user_input = input("\nEnter a movie name you like (or type 'exit' to quit): ")
        
        if user_input.lower() == 'exit':
            print("Exiting... Thank you for using the system!")
            break
            
        results, found = get_recommendations(user_input)
        
        if found:
            print(f"\nTop 10 movies similar to '{user_input}':")
            for i, movie in enumerate(results, 1):
                print(f"{i}. {movie}")
        else:
            print(f"\nSorry, '{user_input}' was not found in our database.")
            print("Tip: Check spelling (e.g., Avatar, Iron Man, Inception)")

# Run the program
if __name__ == "__main__":
    run_recommendation_system()