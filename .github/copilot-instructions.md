# Soccer Highlight Curator - AI Agent Instructions

## Project Overview
This is a soccer highlight curation system using hybrid perception: YOLOv8 tracking + Moondream3 semantic reasoning + LangChain/DSPy agent orchestration. The goal is automated extraction and summarization of key soccer match moments.

## Architecture & Data Flow
```
Raw Video → Frame Buffer → YOLO Detection/ByteTrack → Moondream3 VLM → Event Scoring → Agent Layer → Outputs
```

**Key Components:**
- `src/perception/`: YOLOv8 detector + ByteTrack tracker for players/ball
- `src/vlm/`: Moondream3 client wrapper for semantic enrichment
- `src/highlights/`: Feature extraction, scoring, and clip generation
- `src/agents/`: LangChain tools and DSPy programs for summarization
- `data/matches/`: DuckDB storage for detection timelines and features

## Development Patterns

### Data Storage Convention
- Match data: `data/matches/<match_id>.duckdb` (detection timelines)
- Assets: S3-compatible bucket structure for video clips
- Embeddings: FAISS/Chroma for VLM-generated captions
- Use DuckDB for analytics, Parquet for ML features

### ML Pipeline Structure
- **Detection**: Fine-tuned YOLOv8 on SoccerNet dataset (players, ball, referees)
- **Tracking**: ByteTrack integration with team assignment via HSV k-means
- **VLM Sampling**: Key frames on score changes, penalty box entry, N-second cadence
- **Event Scoring**: Combine detector signals + audio + VLM captions → XGBoost classifier

### Agent Design Pattern
```python
# LangChain tools pattern
EventTimelineTool  # Query detection database
StatsTool         # Generate match statistics
ClipTool          # Extract video segments
```

## Critical Dependencies & Constraints

### Primary Dataset: SoccerNet-v3
- Use public mini-splits for prototyping
- 17 event classes with annotations
- License restrictions: document usage in `DATA_LICENSES.md`

### Model Licensing
- **Moondream3**: Check licensing for SaaS deployment
- **YOLOv8**: Ultralytics license for commercial use
- Fallbacks: LLaVA/InternVL for VLM, template summaries for agents

### Performance Targets
- Detection: mAP@50 > 0.75, ID switches < 5%
- Highlights: < 5% false positives vs SoccerNet events
- System: < 10min processing per 90min match offline

## Development Workflow

### Phase-Based Development
Currently in **Phase 0** (foundations). See `docs/project_plan.md` for complete roadmap.

### Key Commands
```bash
# Environment setup with uv
uv venv && source .venv/bin/activate
uv pip install -e .

# Environment variables
cp .env.example .env  # Configure API keys locally

# Experiment tracking
mlflow ui  # For ML metrics logging

# Video processing
ffmpeg -i input.mp4 -vf fps=1 frames_%04d.jpg  # Frame extraction pattern
```

### Testing Strategy
- Unit tests for synthetic track generation
- Integration tests: highlight windows ±5sec vs labeled events
- Evaluation against SoccerNet annotations (F1, precision/recall)

## Integration Points

### External Services
- **Modal/RunPod**: GPU inference microservices
- **MLflow**: Experiment tracking and model registry
- **FFmpeg**: Video processing and clip generation
- **FastAPI**: Backend orchestrator with caching (Redis)

### File Structure (Planned)
```
src/
├── perception/     # YOLOv8 + ByteTrack modules
├── vlm/           # Moondream3 client + caching
├── highlights/    # Feature extraction + scoring
└── agents/        # LangChain tools + DSPy programs

configs/           # Model configs, hyperparameters
notebooks/         # Prototyping and analysis
tests/            # Unit and integration tests
data/
├── matches/       # DuckDB files per match
└── README         # Dataset documentation
```

## Code Style & Conventions
- Python 3.12+ with type hints, managed via `uv`
- Pre-commit hooks: ruff, black, mypy
- Environment variables in `.env` file (never commit)
- Docker containerization for reproducibility
- Structured logging with OpenTelemetry (production)

## Local Development Constraints
- **M2 MacBook**: Use Metal Performance Shaders (MPS) for PyTorch acceleration
- **Memory**: 16-24GB unified memory - batch sizes accordingly for YOLOv8/Moondream3
- **Video Processing**: Leverage hardware H.264/HEVC encoders via FFmpeg

## Common Pitfalls
- **GPU Memory**: Batch Moondream3 inference, use mixed precision
- **Video Sync**: Use precise timestamps for audio/video alignment
- **Agent Hallucinations**: Add confidence gating and factuality checks
- **Ball Detection**: Consider BallTR for crowded scene occlusions
