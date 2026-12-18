#!/usr/bin/env python3
"""Biên dịch các ví dụ thực trong HDSD, kể cả mã nằm trong verbatim."""
from pathlib import Path
import os
import re
import subprocess
import tempfile
import textwrap

root = Path(__file__).resolve().parent.parent
blocks = re.findall(r"\\begin\{verbatim\}(.*?)\\end\{verbatim\}",
                    (root / "HDSD.tex").read_text(), re.S)
examples = [textwrap.dedent(b.expandtabs(4)).strip() for b in blocks
            if r"\documentclass" in b]
assert len(examples) == 2, "Cần kiểm tra lại số ví dụ tài liệu hoàn chỉnh"
preamble = r"""\documentclass{article}
\usepackage[utf8]{vietnam}
\usepackage{ntheorem}
\usepackage[loigiai]{ex_test}
\usepackage{set_box}
\theoremstyle{immini}
\theoremheaderfont{\bf}
"""
style = next(b for b in blocks if r"\sb@registerStyle{bgBOXnew}" in b)
# Tên mới để kiểm tra đúng cách tạo bản sao, không định nghĩa lại lệnh có sẵn.
style = style.replace("bgBOXnew", "bgBOXdoc")
examples.append(preamble + style + r"""
\newtheorem{docbox}{Ví dụ}
\setTheoBox{docbox}{\bgBOXdoc}
\begin{document}
\begin{docbox}[Nguồn]Khung bên ngoài.\end{docbox}
\hideboxInTcb{docbox}
\begin{tcolorbox}
\begin{docbox}[Nguồn]Nội dung khi bỏ khung.\end{docbox}
\end{tcolorbox}
\end{document}
""")
hidden = next(b for b in blocks if r"\newtheorem*{nxan}" in b)
examples.append(preamble + r"\begin{document}" + hidden + r"\end{document}")
with tempfile.TemporaryDirectory(prefix="set-box-guide-examples-") as tmp:
    for number, source in enumerate(examples, 1):
        work = Path(tmp) / str(number)
        work.mkdir()
        (work / "example.tex").write_text(source)
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
             str(work / "example.tex")],
            cwd=work, env={**os.environ, "TEXINPUTS": f"{root}:"},
            capture_output=True, text=True,
        )
        if result.returncode:
            raise RuntimeError(f"Ví dụ {number}:\n{result.stdout[-3000:]}")
        if number == len(examples):
            output = subprocess.check_output(
                ["pdftotext", str(work / "example.pdf"), "-"], text=True)
            assert "thứ nhất" in output and "thứ tư" in output, repr(output)
            assert "thứ hai" not in output and "thứ ba" not in output
        print(f"OK: ví dụ HDSD {number}/{len(examples)}")
