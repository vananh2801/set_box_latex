#!/usr/bin/env python3
"""Kiểm tra ẩn theo lượt; nhận thư mục chứa set_box.sty để thử bản gốc."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent.parent
package = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root
with tempfile.TemporaryDirectory(prefix="set-box-hide-test-") as work:
    result = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
         "-jobname", "hide", str(root / "tests/hide.tex")],
        cwd=work, env={**os.environ, "TEXINPUTS": f"{package}:{root}:"},
        capture_output=True, text=True,
    )
    if result.returncode:
        print(result.stdout[-3000:])
        sys.exit(result.returncode)
    text = subprocess.check_output(
        ["pdftotext", str(Path(work) / "hide.pdf"), "-"], text=True
    )
    for marker in ("VISIBLEOWNONE", "VISIBLEOWNFOUR", "VISIBLESHAREDONE",
                   "VISIBLESHAREDFOUR", "VISIBLENUMBERSEVEN",
                   "VISIBLERANGEFOUR", "VISIBLENESTEDSIX"):
        assert marker in text, f"Thiếu nội dung cần hiện: {marker}"
    assert "HIDDEN" not in text, "Nội dung cần ẩn vẫn xuất hiện"
    assert "Own 1" not in text and "SharedStar 1" not in text
    print("OK: ẩn theo lượt, bộ đếm riêng/chung, bản sao/thường, khoảng số và lồng")
