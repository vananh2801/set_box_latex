#!/usr/bin/env bash
# Xóa các loại file giống XoaFileRac.bat, tính từ thư mục chứa script.
set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Tương đương del /S: xóa trong cả các thư mục con, bỏ qua dữ liệu Git.
find "$ROOT" -type d -name .git -prune -o -type f \( \
	-name '*.txt' -o -name '*.aux' -o -name '*.dvi' -o \
	-name '*.thm' -o -name '*.log' -o -name '*.out' -o \
	-name '*.toc' -o -name '*.gz' -o -name '*.ilg' -o \
	-name '*.ind' \
\) -exec rm -v -- {} +

# Các lệnh del còn lại chỉ áp dụng tại thư mục chứa script.
find "$ROOT" -maxdepth 1 -type f \( \
	-name '*.nav' -o -name '*.snm' -o -name '*.upa' -o \
	-name '*.answers' -o -name '*.fls' -o -name '*.fdb_latexmk' \
\) -exec rm -v -- {} +
