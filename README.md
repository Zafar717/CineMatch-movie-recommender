# 🎬 CineMatch - Movie Recommender System

CineMatch is a content-based movie recommendation system that suggests similar movies using machine learning and cosine similarity.

## Features

- Recommend movies similar to a selected movie
- Uses cosine similarity on movie metadata
- Interactive Streamlit web application
- Displays movie posters using the OMDb API
- Poster URL caching for faster performance

## Technologies Used

- Python
- Pandas
- Scikit-Learn
- NLTK
- Streamlit
- OMDb API

## Dataset

TMDB 5000 Movies Dataset

## Project Workflow

1. Load TMDB movies and credits datasets
2. Merge datasets
3. Extract genres, keywords, cast, and director
4. Create a combined tags feature
5. Apply text preprocessing and stemming
6. Convert text into vectors using CountVectorizer
7. Calculate cosine similarity
8. Recommend the top 5 most similar movies

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Future Improvements

- Collaborative filtering
- Hybrid recommendation system
- User ratings and reviews
- Personalized recommendations
