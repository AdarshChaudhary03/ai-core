"""
Product Review Intelligence System
Analyzes product reviews using HuggingFace models, datasets, and Gradio
Covers: Sentiment Analysis, Aspect Extraction, Intent Detection, Dataset Processing
"""

import pandas as pd
import gradio as gr
from transformers import pipeline
from collections import Counter
import math

# Load dataset
REVIEWS_DF = pd.read_csv("reviews_dataset.csv")

# Initialize HuggingFace pipelines
sentiment_pipe = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
zero_shot_pipe = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Aspect labels for classification
ASPECTS = ["quality", "durability", "value for money", "customer service", "shipping", "ease of use"]


# ==================== DATASET FUNCTIONS ====================
def get_product_list():
    """Get unique products from dataset"""
    return REVIEWS_DF["product_name"].unique().tolist()


def filter_reviews_by_product(product_name):
    """Filter reviews for specific product"""
    return REVIEWS_DF[REVIEWS_DF["product_name"] == product_name]


# ==================== ANALYSIS FUNCTIONS ====================
def analyze_single_review(review_text):
    """Analyze individual review: sentiment + aspect extraction"""
    if not review_text.strip():
        return "Please enter a review", "", ""
    
    # Sentiment Analysis
    sentiment_result = sentiment_pipe(review_text)[0]
    sentiment = f"{sentiment_result['label']} ({sentiment_result['score']:.1%})"
    
    # Aspect Detection (Zero-shot classification)
    aspect_result = zero_shot_pipe(review_text, ASPECTS)
    top_aspects = "\n".join([
        f"• {aspect.title()}: {score:.1%}" 
        for aspect, score in zip(aspect_result["labels"][:3], aspect_result["scores"][:3])
    ])
    
    # Extract actionable insights
    keywords = extract_keywords(review_text)
    
    return sentiment, top_aspects, keywords


def extract_keywords(text):
    """Extract key positive/negative phrases"""
    positive_words = ["amazing", "great", "excellent", "perfect", "love", "incredible", "best", "awesome", "good"]
    negative_words = ["bad", "terrible", "worst", "broken", "waste", "failed", "disappointed", "poor", "useless"]
    
    text_lower = text.lower()
    found_positive = [w for w in positive_words if w in text_lower]
    found_negative = [w for w in negative_words if w in text_lower]
    
    result = ""
    if found_positive:
        result += f"✅ Positive: {', '.join(found_positive)}\n"
    if found_negative:
        result += f"❌ Negative: {', '.join(found_negative)}"
    
    return result if result else "No strong keywords detected"


# ==================== PRODUCT ANALYSIS ====================
def analyze_product(product_name):
    """Get comprehensive insights about a specific product from dataset"""
    if not product_name:
        return "Select a product", "", "", ""
    
    product_reviews = filter_reviews_by_product(product_name)
    
    if product_reviews.empty:
        return "No reviews found", "", "", ""
    
    # Overall stats
    total_reviews = len(product_reviews)
    avg_rating = product_reviews["rating"].mean()
    
    # Sentiment distribution
    sentiments = []
    for review in product_reviews["review_text"]:
        sentiment = sentiment_pipe(review)[0]
        sentiments.append(sentiment["label"])
    
    sentiment_counts = Counter(sentiments)
    positive_pct = (sentiment_counts.get("POSITIVE", 0) / total_reviews) * 100 if total_reviews > 0 else 0
    negative_pct = (sentiment_counts.get("NEGATIVE", 0) / total_reviews) * 100 if total_reviews > 0 else 0
    
    # Summary
    summary = f"""
📊 Product Analysis: {product_name}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total Reviews: {total_reviews}
Average Rating: ⭐ {avg_rating:.1f}/5
Positive Sentiment: {positive_pct:.0f}%
Negative Sentiment: {negative_pct:.0f}%

Recent Reviews: {total_reviews} found in dataset
Rating Distribution:
  5★: {len(product_reviews[product_reviews['rating']==5])} reviews
  4★: {len(product_reviews[product_reviews['rating']==4])} reviews
  3★: {len(product_reviews[product_reviews['rating']==3])} reviews
  2★: {len(product_reviews[product_reviews['rating']==2])} reviews
  1★: {len(product_reviews[product_reviews['rating']==1])} reviews
    """
    
    # Top issues/praise
    all_reviews_text = " ".join(product_reviews["review_text"].tolist())
    issues = extract_keywords(all_reviews_text)
    
    return summary, issues, str(product_reviews[["reviewer", "rating", "review_text"]].to_string())


def get_reviews_table(product_name):
    """Return formatted table of all reviews for a product"""
    if not product_name:
        return ""
    
    product_reviews = filter_reviews_by_product(product_name)
    return product_reviews[["reviewer", "rating", "review_text"]].to_string()


# ==================== COMPARISON ====================
def compare_products(product1, product2):
    """Compare two products based on reviews"""
    if not product1 or not product2:
        return "Select two different products"
    
    reviews1 = filter_reviews_by_product(product1)
    reviews2 = filter_reviews_by_product(product2)
    
    if reviews1.empty or reviews2.empty:
        return "One or both products have no reviews"
    
    avg1 = reviews1["rating"].mean()
    avg2 = reviews2["rating"].mean()
    
    comparison = f"""
🏆 Product Comparison
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{product1}:
  • Average Rating: ⭐ {avg1:.1f}/5
  • Total Reviews: {len(reviews1)}
  • Rating Range: {reviews1['rating'].min()}-{reviews1['rating'].max()}

{product2}:
  • Average Rating: ⭐ {avg2:.1f}/5
  • Total Reviews: {len(reviews2)}
  • Rating Range: {reviews2['rating'].min()}-{reviews2['rating'].max()}

Winner: {"🥇 " + product1 if avg1 > avg2 else "🥇 " + product2 if avg2 > avg1 else "🤝 Tie"}
    """
    
    return comparison


# ==================== GRADIO INTERFACE ====================
def create_interface():
    """Build complete Gradio interface"""
    
    with gr.Blocks(title="Product Review Intelligence") as demo:
        gr.Markdown("# 📝 Product Review Intelligence System")
        gr.Markdown("AI-powered analysis of product reviews using HuggingFace Models & Datasets")
        
        # ===== TAB 1: SINGLE REVIEW ANALYSIS =====
        with gr.Tab("1️⃣ Analyze Review"):
            gr.Markdown("### Analyze Individual Review")
            gr.Markdown("Extract sentiment, aspects, and key insights from a single review")
            
            review_input = gr.Textbox(
                label="Review Text",
                placeholder="e.g., Amazing product! Great quality and fast shipping. Highly recommend!",
                lines=4
            )
            analyze_btn = gr.Button("Analyze Review", variant="primary")
            
            with gr.Row():
                sentiment_output = gr.Textbox(label="Sentiment", interactive=False)
                aspects_output = gr.Textbox(label="Key Aspects", interactive=False)
            
            keywords_output = gr.Textbox(label="Keywords", interactive=False)
            
            analyze_btn.click(
                analyze_single_review, 
                inputs=review_input, 
                outputs=[sentiment_output, aspects_output, keywords_output]
            )
        
        # ===== TAB 2: PRODUCT ANALYSIS =====
        with gr.Tab("2️⃣ Product Insights"):
            gr.Markdown("### Analyze Product from Dataset")
            gr.Markdown("Get comprehensive insights from all reviews of a product")
            
            # Get products from dataset
            products = get_product_list()
            
            product_select = gr.Dropdown(
                label="Select Product",
                choices=products,
                value=products[0] if products else None
            )
            analyze_product_btn = gr.Button("Analyze Product", variant="primary")
            
            summary_output = gr.Textbox(label="Summary", interactive=False, lines=8)
            
            with gr.Row():
                issues_output = gr.Textbox(label="Key Issues/Praise", interactive=False)
                ratings_output = gr.Textbox(label="All Reviews", interactive=False, lines=6)
            
            analyze_product_btn.click(
                analyze_product,
                inputs=product_select,
                outputs=[summary_output, issues_output, ratings_output]
            )
        
        # ===== TAB 3: PRODUCT COMPARISON =====
        with gr.Tab("3️⃣ Compare Products"):
            gr.Markdown("### Compare Two Products")
            gr.Markdown("See how two products compare based on customer reviews")
            
            with gr.Row():
                comp_product1 = gr.Dropdown(
                    label="Product 1",
                    choices=products,
                    value=products[0] if len(products) > 0 else None
                )
                comp_product2 = gr.Dropdown(
                    label="Product 2",
                    choices=products,
                    value=products[1] if len(products) > 1 else None
                )
            
            compare_btn = gr.Button("Compare", variant="primary")
            comparison_output = gr.Textbox(label="Comparison Results", interactive=False, lines=8)
            
            compare_btn.click(
                compare_products,
                inputs=[comp_product1, comp_product2],
                outputs=comparison_output
            )
        
        # ===== TAB 4: DATASET OVERVIEW =====
        with gr.Tab("4️⃣ Dataset Stats"):
            gr.Markdown("### Dataset Overview")
            gr.Markdown("Summary statistics of the entire reviews dataset")
            
            # Calculate stats
            total_reviews = len(REVIEWS_DF)
            unique_products = REVIEWS_DF["product_name"].nunique()
            avg_rating = REVIEWS_DF["rating"].mean()
            
            stats_text = f"""
📈 Dataset Statistics
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Total Reviews: {total_reviews}
Unique Products: {unique_products}
Unique Reviewers: {REVIEWS_DF["reviewer"].nunique()}
Average Rating: ⭐ {avg_rating:.2f}/5

Rating Breakdown:
  5★: {len(REVIEWS_DF[REVIEWS_DF['rating']==5])} reviews ({len(REVIEWS_DF[REVIEWS_DF['rating']==5])/total_reviews*100:.0f}%)
  4★: {len(REVIEWS_DF[REVIEWS_DF['rating']==4])} reviews ({len(REVIEWS_DF[REVIEWS_DF['rating']==4])/total_reviews*100:.0f}%)
  3★: {len(REVIEWS_DF[REVIEWS_DF['rating']==3])} reviews ({len(REVIEWS_DF[REVIEWS_DF['rating']==3])/total_reviews*100:.0f}%)
  2★: {len(REVIEWS_DF[REVIEWS_DF['rating']==2])} reviews ({len(REVIEWS_DF[REVIEWS_DF['rating']==2])/total_reviews*100:.0f}%)
  1★: {len(REVIEWS_DF[REVIEWS_DF['rating']==1])} reviews ({len(REVIEWS_DF[REVIEWS_DF['rating']==1])/total_reviews*100:.0f}%)

Dataset File: reviews_dataset.csv
            """
            
            gr.Textbox(value=stats_text, label="Statistics", interactive=False, lines=12)
        
        gr.Markdown("---")
        gr.Markdown("**Models Used**: DistilBERT (Sentiment) | BART (Zero-shot) | **Dataset**: reviews_dataset.csv")
    
    return demo


if __name__ == "__main__":
    demo = create_interface()
    demo.launch(share=True)
