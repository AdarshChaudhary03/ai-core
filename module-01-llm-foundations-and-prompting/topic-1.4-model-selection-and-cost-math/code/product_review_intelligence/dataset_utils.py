"""
Utility functions for dataset processing and analysis
Self-contained functions for loading and processing the reviews dataset
"""

import pandas as pd
from typing import List, Dict, Tuple
from collections import Counter

def load_reviews_dataset(filepath: str = "reviews_dataset.csv") -> pd.DataFrame:
    """Load reviews dataset from CSV"""
    return pd.read_csv(filepath)


def get_product_stats(df: pd.DataFrame, product_name: str) -> Dict:
    """Get statistics for a specific product"""
    product_df = df[df["product_name"] == product_name]
    
    if product_df.empty:
        return {
            "product_name": product_name,
            "total_reviews": 0,
            "avg_rating": 0,
            "error": "Product not found"
        }
    
    return {
        "product_name": product_name,
        "total_reviews": len(product_df),
        "avg_rating": product_df["rating"].mean(),
        "min_rating": product_df["rating"].min(),
        "max_rating": product_df["rating"].max(),
        "rating_std": product_df["rating"].std(),
        "unique_reviewers": product_df["reviewer"].nunique(),
        "date_range": f"{product_df['date'].min()} to {product_df['date'].max()}"
    }


def get_top_products(df: pd.DataFrame, n: int = 5) -> List[Tuple[str, float]]:
    """Get top N products by average rating"""
    product_ratings = df.groupby("product_name")["rating"].mean().sort_values(ascending=False)
    return list(product_ratings.head(n).items())


def get_sentiment_distribution(df: pd.DataFrame, product_name: str = None) -> Dict:
    """Count rating distribution (1-5 stars)"""
    if product_name:
        df = df[df["product_name"] == product_name]
    
    rating_count = df["rating"].value_counts().sort_index(ascending=False)
    
    return {
        "5_stars": int(rating_count.get(5, 0)),
        "4_stars": int(rating_count.get(4, 0)),
        "3_stars": int(rating_count.get(3, 0)),
        "2_stars": int(rating_count.get(2, 0)),
        "1_stars": int(rating_count.get(1, 0)),
        "total": len(df)
    }


def get_recent_reviews(df: pd.DataFrame, days: int = 7, limit: int = 5) -> pd.DataFrame:
    """Get most recent reviews (for real dataset with actual dates)"""
    return df.nlargest(limit, "date")


def extract_review_summary(reviews: List[str], max_words: int = 100) -> str:
    """Create summary from list of reviews"""
    all_text = " ".join(reviews)
    words = all_text.split()[:max_words]
    return " ".join(words) + "..."


if __name__ == "__main__":
    # Example usage
    df = load_reviews_dataset()
    
    print("Dataset loaded:")
    print(f"  Total reviews: {len(df)}")
    print(f"  Products: {df['product_name'].nunique()}")
    print()
    
    print("Top 3 Products by Rating:")
    for product, rating in get_top_products(df, 3):
        print(f"  {product}: {rating:.1f}⭐")
    print()
    
    print("Example Product Stats (Wireless Headphones):")
    stats = get_product_stats(df, "Wireless Headphones")
    for key, value in stats.items():
        print(f"  {key}: {value}")
