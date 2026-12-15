YOUTUBE ANALYTICS WEBSITE - SETUP

1. Extract this ZIP into your existing YouTube_Analytics_Project folder.
2. Keep your existing youtube_analytics.db file in the same folder as app.py.
3. Your database must contain a table named youtube_videos with these columns:
   video_id, title, channel_title, category_name, views, likes
4. Open Command Prompt in this folder and run:
      python -m pip install flask
      python app.py
5. Open this address in Chrome:
      http://127.0.0.1:5000

IMPORTANT:
- Do not delete or replace your existing youtube_analytics.db file.
- This website uses Chart.js from a CDN, so an internet connection is needed
  to load the charts in the browser.
- If you run from Jupyter instead of Command Prompt, use:
      %run app.py
  The app.py file already disables Flask's reloader for Jupyter compatibility.
- This is a local development server for your project demonstration, not a
  production deployment.
