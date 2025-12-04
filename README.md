# omega-week2
# Bank Reviews — Task 1
## Objective
Scrape 400+ reviews per bank (3 banks = 1,200+) from Google Play, preprocess, and produce a clean CSV for analysis.
## How to run
1. Create & activate virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Run the config: `src/config.py` with real package names
4. Run the scraper: `python src/scrape.py`
5. Run the preprocessor: `python src/preprocess.py`
6. run the EDA: `python src/processing_eda.ipynb`
7. Final CSV will be at `data/processed/bank_reviews_all.csv`
## Git
Work on branch `task-1`, commit frequently. Example commit messages:
- feat: add scraper script
- fix: handle datetime parsing
- chore: update requirements
- docs: add README and methodology
## Methodology
- Use google_play_scraper to fetch reviews (sorted by newest)
- Save raw CSV per bank to `data/raw`
- Load raw CSVs, deduplicate, normalize dates, drop missing review text
- Save final CSV with columns: review, rating, date, bank, source

