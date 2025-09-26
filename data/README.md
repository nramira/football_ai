# Data Directory Structure

This directory contains match data, models, and assets for the soccer highlight curator.

## Structure
```
data/
├── matches/           # DuckDB files per match (timeline data)
├── models/           # Trained model weights
├── videos/           # Raw match videos (not committed)
├── clips/            # Generated highlight clips
└── embeddings/       # VLM caption embeddings (FAISS/Chroma)
```

## Match Data Format
Each match is stored as `matches/<match_id>.duckdb` containing:
- Detection timelines (player/ball positions per frame)
- Event annotations
- Feature vectors for highlight scoring
- VLM captions and metadata

## Usage Notes
- Video files are not committed to git (see .gitignore)
- Use symbolic links or mount points for large video datasets
- DuckDB files can be queried directly or via pandas/polars
- All timestamps are in seconds from match start

## Dataset Sources
See `DATA_LICENSES.md` in project root for licensing information.
