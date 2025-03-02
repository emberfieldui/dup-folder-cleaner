from pathlib import Path
from dupclean.core import compute_folder_signature


def test_empty_signature(tmp_path: Path):
    sig = compute_folder_signature(tmp_path)
    assert sig[0] == 0
    assert isinstance(sig[1], tuple)


def test_same_content_same_signature(tmp_path: Path):
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "x.txt").write_text("hello")
    (tmp_path / "b").mkdir()
    (tmp_path / "b" / "x.txt").write_text("hello")

    sig_a = compute_folder_signature(tmp_path / "a")
    sig_b = compute_folder_signature(tmp_path / "b")
    assert sig_a == sig_b

