"""Basic test for package structure."""


def test_package_imports() -> None:
    """Test that main package modules can be imported."""
    try:
        import src  # noqa: I001
        import src.perception
        import src.vlm
        import src.highlights
        import src.agents  # noqa: F401

        assert True
    except ImportError as e:
        assert False, f"Failed to import package modules: {e}"


def test_version() -> None:
    """Test that package version is defined."""
    import src

    assert hasattr(src, "__version__")
    assert isinstance(src.__version__, str)
