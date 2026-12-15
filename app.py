from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "youtube_analytics.db")


def fetch_all(query):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(query).fetchall()]


def fetch_one(query):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute(query).fetchone()
        return dict(row) if row else {}


@app.route("/")
def home():
    if not os.path.exists(DB_PATH):
        return (
            "Database not found. Copy your youtube_analytics.db file "
            "into the same folder as app.py, then refresh this page.",
            500
        )

    # These columns match the cleaned YouTube dataset used in this project.
    stats = fetch_one("""
        SELECT
            COUNT(DISTINCT video_id) AS total_videos,
            COALESCE(SUM(views), 0) AS total_views_in_records,
            COALESCE(SUM(likes), 0) AS total_likes_in_records,
            COUNT(DISTINCT channel_title) AS total_channels
        FROM youtube_videos
    """)

    top_videos = fetch_all("""
        SELECT video_id, title, channel_title,
               MAX(views) AS views, MAX(likes) AS likes
        FROM youtube_videos
        GROUP BY video_id, title, channel_title
        ORDER BY views DESC
        LIMIT 10
    """)

    category_counts = fetch_all("""
        SELECT category_name, COUNT(DISTINCT video_id) AS total_videos
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY total_videos DESC
    """)

    category_views = fetch_all("""
        SELECT category_name,
               ROUND(AVG(views), 0) AS average_views
        FROM youtube_videos
        GROUP BY category_name
        ORDER BY average_views DESC
        LIMIT 12
    """)

    engagement = fetch_all("""
        SELECT video_id, title,
               MAX(views) AS views, MAX(likes) AS likes
        FROM youtube_videos
        GROUP BY video_id, title
        HAVING MAX(views) > 0
        ORDER BY views DESC
        LIMIT 250
    """)

    return render_template(
        "index.html",
        stats=stats,
        top_videos=top_videos,
        category_counts=category_counts,
        category_views=category_views,
        engagement=engagement
    )


if __name__ == "__main__":
    # use_reloader=False avoids Jupyter's automatic-reloader SystemExit issue.
    app.run(debug=True, use_reloader=False)
