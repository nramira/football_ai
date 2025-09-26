# Soccer Highlight Curator – Project Plan

_Last updated: 2025-09-26_

## 1. Vision & Objectives
- Build an automated highlight curator for soccer matches that identifies, summarizes, and packages key moments for fans, analysts, and content teams.
- Showcase hybrid perception: fast YOLO tracking + Moondream3 semantic reasoning + agentic orchestration (LangChain, DSPy).
- Produce a portfolio-ready demo with clear business value (media automation, club analytics, fan engagement).

### Success Criteria
- Detect and label players/ball with F1 > 0.75 on SoccerNet mini-eval.
- Automatically extract at least three high-quality highlights per full match with < 5% false positives.
- Generate multi-modal outputs: trimmed clip, textual recap, stats snapshot, optional audio commentary.
- Cloud-hosted demo (dashboard + API) with reproducible setup (Docker + README + tests).

## 2. Core Use Cases
1. **Automated highlight reel** – produce match summaries for social media within minutes post-game.
2. **Interactive fan bot** – answer queries about players, events, momentum swings using highlight database.
3. **Analyst toolkit** (stretch) – tactical breakdowns (pressing sequences, heatmaps) leveraging pose/trajectory.

## 3. Technical Overview
- **Pipeline**
  1. Video ingestion & decoding
  2. Real-time detection & tracking (YOLOv8 + ByteTrack)
  3. Semantic enrichment (Moondream3 captions/detections)
  4. Event scoring & classification
  5. Agent orchestration (LangChain + DSPy)
  6. Output generation (clips, reports, commentary, bot responses)
- **Data flow**: Raw video  Frame buffer  Detector/Tracker output  Feature store (DuckDB/Parquet)  Event timeline  Agent layer  Frontend/API.

## 4. Data Strategy
- **Primary dataset**: [SoccerNet-v3](https://www.soccer-net.org/) (broadcast videos, annotations for 17 event classes, player tracks, replays).
  - Start with public mini-splits for prototyping; request full access if needed.
- **Supplementary**
  - Metrica Sports open matches (positional data, additional camera angles).
  - YouTube Creative Commons matches (ensure local-only use; respect ToS).
  - Synthetic augmentation (Blur, brightness, crowd noise, time-of-day) via Albumentations + AugLy.
- **Labeling**
  - Use existing SoccerNet annotations for supervised training.
  - Add custom tags ("counter-attack", "VAR check") via CVAT, focusing on highlight differentiation.
- **Data governance**
  - Track provenance & usage rights in `DATA_LICENSES.md`.
  - Anonymize crowd faces or blur if required for compliance.

## 5. Tooling & Stack
- **Languages**: Python 3.11, TypeScript (frontend if using Next.js).
- **ML**: PyTorch, Ultralytics YOLOv8, MMDetection, MMPose, OpenCV, Moondream3 (Transformers).
- **Agents**: LangChain, DSPy, Hugging Face Inference for fallback LLMs.
- **Data**: DuckDB, Parquet, Pandas, Polars, Weights & Biases (experiments).
- **Infra**: Docker, Poetry/uv for deps, Prefect/Celery (pipelines), Modal/RunPod (GPU inference), Vercel/Streamlit Cloud (frontend).
- **CI/CD**: GitHub Actions (lint, tests, type-check, build containers).

## 6. Infrastructure Plan
- **Dev**: Local GPU or cloud notebook (Lambda, Paperspace). Use `docker compose` for reproducible services.
- **Prod Demo**
  - Detection microservice on GPU node (Modal/RunPod) with REST interface.
  - Moondream3 microservice (batched inference, caching, rate limiting).
  - Backend orchestrator (FastAPI + LangChain) on CPU instance.
  - Storage: S3-compatible bucket for assets; PostgreSQL/Timescale or Supabase for metadata.
  - Frontend: Streamlit app MVP; optional upgrade to Next.js for richer UX.
- **Monitoring**: Prometheus/Grafana (optional), logging via OpenTelemetry.

## 7. Roadmap & Backlog

### Phase 0 – Foundations (Week 1)
- [ ] Set up repo structure (`src/`, `notebooks/`, `tests/`, `configs/`, `data/README`).
- [ ] Configure dependency manager (Poetry or uv) + Dockerfile + `.pre-commit` hooks (ruff, black, mypy).
- [ ] Draft `DATA_LICENSES.md` and document SoccerNet usage.
- [ ] Prototype video frame extraction notebook on sample match.

### Phase 1 – Detection & Tracking (Week 2)
- [ ] Implement YOLOv8 inference wrapper (`src/perception/detector.py`).
- [ ] Fine-tune YOLO on SoccerNet mini-split (players, ball, referees); log metrics to W&B.
- [ ] Integrate ByteTrack (`src/perception/tracker.py`) + unit tests with synthetic tracks.
- [ ] Color-based team assignment module (HSV k-means) with evaluation on sample frames.
- [ ] Persist detection timeline to DuckDB (`data/matches/<match_id>.duckdb`).

### Phase 2 – Semantic Enrichment (Week 3)
- [ ] Build Moondream3 client wrapper with encoding cache (`src/vlm/moondream_client.py`).
- [ ] Design sampling strategy for key frames (score change, penalty box entry, N-second cadence).
- [ ] Generate enriched captions + object detections; store in embeddings table (FAISS/Chroma).
- [ ] Evaluate caption relevance vs. ground-truth events (manual spot-check + BLEU/ROUGE heuristics).

### Phase 3 – Event Scoring & Highlight Selection (Week 4)
- [ ] Feature extractor (`src/highlights/features.py`) combining detector, tracker, audio, VLM signals.
- [ ] Baseline heuristic scorer (goal proximity, ball speed, crowd noise) + thresholds.
- [ ] Train lightweight classifier (XGBoost/Temporal Conv) on SoccerNet events for improved precision.
- [ ] Clip generator (`src/highlights/clipper.py`) using FFmpeg bindings.
- [ ] Unit/integration tests: ensure highlight windows align with labeled events ±5 seconds.

### Phase 4 – Agent Layer (Week 5)
- [ ] Implement LangChain tools: `EventTimelineTool`, `StatsTool`, `ClipTool`.
- [ ] Draft DSPy program for summary prompt templates (fan, analyst, commentator styles).
- [ ] Build backend orchestrator (FastAPI) exposing endpoints: `/highlights`, `/summary`, `/qa`.
- [ ] Add caching + rate limiting (Redis) for repeated questions.

### Phase 5 – Frontend & UX (Week 6)
- [ ] Streamlit dashboard MVP (timeline, highlight cards, embedded video, stats side panel).
- [ ] Optional Next.js UI with Vercel deployment + authentication stub.
- [ ] Integrate Discord/Telegram bot leveraging backend `/qa` endpoint.
- [ ] Add export options: MP4 w/ overlays, JSON report, PDF summary.

### Phase 6 – Automated Commentary (Stretch)
- [ ] Narrative planner (agent state machine tracking storyline variables).
- [ ] TTS pipeline (ElevenLabs/Coqui) with configurable voice & language.
- [ ] Sync commentary audio with video playback; evaluate latency.

### Phase 7 – Quality, Ops, Polish
- [ ] Set up CI (lint, unit tests, pytest integration pipeline).
- [ ] Performance profiling (GPU utilization, throughput stats) & optimization (mixed precision, batching).
- [ ] Deploy cloud demo with sample match; document setup scripts.
- [ ] Final README + architecture diagram + demo video + case study write-up.
- [ ] Collect feedback (user testing) and iterate on false positives/negatives.

## 8. Metrics & Evaluation
- **Detection**: mAP@50 for players/ball, IDF1 for tracking, ID switches < 5% per match.
- **Highlights**: Precision/recall against SoccerNet event annotations; user-rated highlight quality.
- **Agent outputs**: BLEU/ROUGE vs. human-written summaries; qualitative review for correctness.
- **System**: End-to-end processing time per 90-min match < 10 min (offline), < 5 s for ad-hoc queries.

## 9. Risks & Mitigation
| Risk | Impact | Mitigation |
| --- | --- | --- |
| Moondream3 licensing limits public SaaS | High | Restrict demo to portfolio use, add auth, document license; evaluate LLaVA/InternVL fallback |
| Ball detection accuracy low in crowded scenes | Medium | Incorporate dedicated ball tracker (BallTR), augment training with synthetic occlusions |
| Dataset licensing/availability | Medium | Maintain license registry, request formal access, rely on open splits for public demo |
| GPU cost for inference | Medium | Batch requests, use spot instances, cache captions, allow CPU-only fallback with reduced FPS |
| Agent hallucinations | Medium | Add confidence gating, factuality checks, fallback to template-based summaries |
| Audio/Video sync drift | Low | Use precise timestamps, re-encode with `ffmpeg` concat filters |

## 10. Immediate Next Steps
1. Initialize repo scaffolding + dependency management.
2. Acquire SoccerNet mini dataset; store in structured directory.
3. Build first notebook to run YOLOv8 inference on a sample clip and visualize detections.
4. Draft experiment tracking setup (W&B project).
5. Create issue tracker (GitHub Projects board) using backlog above.

## 11. References & Resources
- SoccerNet: https://www.soccer-net.org/
- Ultralytics YOLOv8 docs: https://docs.ultralytics.com/
- ByteTrack paper & GitHub: https://github.com/ifzhang/ByteTrack
- Moondream3 model card: https://huggingface.co/moondream/moondream3-preview
- LangChain + DSPy docs: https://python.langchain.com/, https://github.com/stanfordnlp/dspy
- Highlight detection research: "SoccerNet Challenge: Autonomous Camera Systems" (CVPR 2021)
