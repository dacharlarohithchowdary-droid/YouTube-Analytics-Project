
from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)

# Database configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "youtube_analytics.db")


# Fetch multiple database records
def fetch_all(query):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return [
            dict(row)
            for row in conn.execute(query).fetchall()
        ]


# Fetch one database record
def fetch_one(query):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(query).fetchone()
        return dict(row) if row else {}


@app.route("/")
def home():

    # Check database availability
    if not os.path.exists(DB_PATH):
        return (
            "Database not found. Keep youtube_analytics.db "
            "in the same folder as app.py.",
            500
        )

    # -----------------------------------------
    # 1. DASHBOARD STATISTICS
    # -----------------------------------------

    stats = fetch_one("""
        SELECT
            COUNT(DISTINCT video_id) AS total_videos,
            COALESCE(SUM(views), 0) AS total_views_in_records,
            COALESCE(SUM(likes), 0) AS total_likes_in_records,
            COUNT(DISTINCT channel_title) AS total_channels
        FROM youtube_videos
    """)

    # -----------------------------------------
    # 2. TOP 10 UNIQUE VIDEOS
    # -----------------------------------------

    top_videos = fetch_all("""
        SELECT
            video_id,
            title,
            channel_title,
            MAX(views) AS views,
            MAX(likes) AS likes
        FROM youtube_videos
        GROUP BY video_id, title, channel_title
        ORDER BY views DESC
        LIMIT 10
    """)

    # -----------------------------------------
    # 3. TOTAL VIEWS BY CATEGORY
    # -----------------------------------------

    category_total_views = fetch_all("""
        SELECT
            category_name,
            SUM(views) AS total_views
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY total_views DESC
    """)

    # -----------------------------------------
    # 4. TOP 10 YOUTUBE CHANNELS
    # -----------------------------------------

    top_channels = fetch_all("""
        SELECT
            channel_title,
            SUM(views) AS total_views
        FROM youtube_videos
        GROUP BY channel_title
        ORDER BY total_views DESC
        LIMIT 10
    """)

    # -----------------------------------------
    # 5. AVERAGE LIKES BY CATEGORY
    # -----------------------------------------

    average_likes = fetch_all("""
        SELECT
            category_name,
            ROUND(AVG(likes), 2) AS average_likes
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY average_likes DESC
    """)

    # -----------------------------------------
    # 6. ENGAGEMENT RATE BY CATEGORY
    # -----------------------------------------

    engagement_by_category = fetch_all("""
        SELECT
            category_name,
            ROUND(
                (
                    SUM(likes) +
                    SUM(dislikes) +
                    SUM(comment_count)
                ) * 100.0 / NULLIF(SUM(views), 0),
                2
            ) AS engagement_rate
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY engagement_rate DESC
    """)

    # -----------------------------------------
    # 7. CATEGORY DISTRIBUTION
    # -----------------------------------------

    category_counts = fetch_all("""
        SELECT
            category_name,
            COUNT(DISTINCT video_id) AS total_videos
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY total_videos DESC
    """)

    # -----------------------------------------
    # 8. AVERAGE VIEWS BY CATEGORY
    # Keep existing dashboard functionality
    # -----------------------------------------

    category_views = fetch_all("""
        SELECT
            category_name,
            ROUND(AVG(views), 0) AS average_views
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY average_views DESC
        LIMIT 12
    """)

    # -----------------------------------------
    # 9. VIDEO ENGAGEMENT DATA
    # Keep existing scatter chart functionality
    # -----------------------------------------

    engagement = fetch_all("""
        SELECT
            video_id,
            title,
            MAX(views) AS views,
            MAX(likes) AS likes
        FROM youtube_videos
        GROUP BY video_id, title
        HAVING MAX(views) > 0
        ORDER BY views DESC
        LIMIT 250
    """)

    # -----------------------------------------
    # SEND DATA TO DASHBOARD
    # -----------------------------------------

    return render_template(
        "index.html",
        stats=stats,
        top_videos=top_videos,
        top_channels=top_channels,
        category_total_views=category_total_views,
        average_likes=average_likes,
        engagement_by_category=engagement_by_category,
        category_counts=category_counts,
        category_views=category_views,
        engagement=engagement
    )


if __name__ == "__main__":
    app.run(
        debug=True,
        use_reloader=False
    )
