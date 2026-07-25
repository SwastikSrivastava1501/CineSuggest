# CineSuggest

**🔗 Live Demo:** https://cinesuggest-lpozswpujsrf8wgjtdvogg.streamlit.app/

A movie recommender app built with Streamlit, cosine-similarity based recommendations, and TMDB posters.

## Files
- `app.py` — the Streamlit app
- `movie_dict.pkl` — movie metadata
- `similarity.pkl` — precomputed similarity matrix
- `requirements.txt` — Python dependencies
- `.streamlit/secrets.toml.example` — template for your local TMDB API key (copy to `secrets.toml`, never commit the real one)

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy live via GitHub + Streamlit Community Cloud

### 1. Get a free TMDB API key
Sign up at https://www.themoviedb.org/ → Settings → API → request a key (v3 auth).

### 2. Push this folder to GitHub
```bash
cd CineSuggest
git init
git add .
git commit -m "Initial commit: CineSuggest app"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```
The `.gitignore` already keeps your real `secrets.toml` out of the repo — only commit the `.example` file.

### 3. Deploy on Streamlit Community Cloud (free)
1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click **New app**.
3. Pick your repo, branch (`main`), and set the main file path to `app.py`.
4. Before or after deploying, open **Settings → Secrets** for the app and add:
   ```toml
   TMDB_API_KEY = "your_actual_key_here"
   ```
5. Click **Deploy**. Streamlit installs `requirements.txt` and starts the app — you'll get a live URL like `https://<your-app-name>.streamlit.app`.

That's it — the app is now live and will redeploy automatically whenever you push new commits to `main`.

### Notes
- Both pickle files together are ~18 MB, well under GitHub's 100 MB per-file limit, so no Git LFS is needed.
- If posters don't show, double check the secret key name is exactly `TMDB_API_KEY` and that your TMDB key is active (new keys can take a few minutes to activate).
