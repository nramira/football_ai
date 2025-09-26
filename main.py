"""Main entry point for Soccer Highlight Curator."""

import sys
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))


def main() -> None:
    """Main entry point - currently in Phase 0 (foundations)."""
    print("⚽ Soccer Highlight Curator v0.1.0")
    print("🚧 Currently in Phase 0 - Foundation Setup")
    print()
    print("📋 Phase 0 Checklist:")
    print("  ✅ Repo structure created")
    print("  ✅ Dependencies configured (pyproject.toml)")
    print("  ✅ Docker setup ready")
    print("  ✅ Pre-commit hooks configured")
    print("  ✅ Data licensing documented")
    print("  ✅ Prototype notebook created")
    print()
    print("🎯 Next Steps:")
    print("  1. Run: uv venv && source .venv/bin/activate")
    print("  2. Run: uv pip install -e .")
    print("  3. Run: pre-commit install")
    print("  4. Open: notebooks/01_video_prototype.ipynb")
    print("  5. Start: mlflow ui")
    print()
    print("📚 See docs/project_plan.md for full roadmap")


if __name__ == "__main__":
    main()
