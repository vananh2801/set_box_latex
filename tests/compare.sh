#!/usr/bin/env bash
# So sánh hồi quy từng pixel cho set_box.sty.
#   tests/compare.sh            biên dịch và so với tests/baseline/*.md5
#   tests/compare.sh --update   sinh lại baseline (chỉ chạy trên code gốc đã tin cậy)
# Ảnh của các trang khác biệt được giữ trong tests/out/<tên>/ để xem.
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TESTS="$ROOT/tests"
OUT="$TESTS/out"
BASE="$TESTS/baseline"
DPI=100
UPDATE=0
[ "${1:-}" = "--update" ] && UPDATE=1
# Tài liệu cần so sánh: <đường dẫn tương đối so với ROOT>
# Một số khung dùng "random steps" của tikz; cố định hạt giống để đầu ra ổn định
SEED='\AtBeginDocument{\ifdefined\pgfmathsetseed\pgfmathsetseed{1}\fi}'
DOCS=("tests/regress.tex" "tests/compat.tex" "example.tex" "HDSD.tex")

mkdir -p "$BASE"
rm -rf "$OUT"
mkdir -p "$OUT"
fail=0

for doc in "${DOCS[@]}"; do
	name="$(basename "$doc" .tex)"
	dir="$OUT/$name"
	mkdir -p "$dir"
	# Hai lượt để mục lục và tham chiếu ổn định
	for pass in 1 2; do
		if ! (cd "$ROOT" && TEXINPUTS="$ROOT:" pdflatex -interaction=nonstopmode -halt-on-error \
			-output-directory "$dir" -jobname "$name" "$SEED\\input{$doc}" >"$dir/pdflatex$pass.out" 2>&1); then
			echo "LỖI biên dịch: $doc (lượt $pass), xem $dir/pdflatex$pass.out"
			fail=1
			continue 2
		fi
	done
	pdftoppm -r "$DPI" "$dir/$name.pdf" "$dir/page"
	if ! ls "$dir"/page-*.ppm >/dev/null 2>&1; then
		echo "LỖI pdftoppm: $name"
		fail=1
		continue
	fi
	(cd "$dir" && md5sum page-*.ppm >"$name.md5")
	if [ "$UPDATE" = 1 ]; then
		cp "$dir/$name.md5" "$BASE/$name.md5"
		echo "Đã cập nhật baseline: $name ($(wc -l <"$dir/$name.md5") trang)"
	elif [ ! -f "$BASE/$name.md5" ]; then
		echo "THIẾU baseline: $name"
		fail=1
	elif diff -u "$BASE/$name.md5" "$dir/$name.md5" >"$dir/diff.txt"; then
		echo "OK:   $name ($(wc -l <"$dir/$name.md5") trang giống từng pixel)"
	else
		echo "KHÁC: $name"
		grep '^[-+][0-9a-f]' "$dir/diff.txt" | head -20
		fail=1
	fi
done

if [ "$fail" = 0 ]; then
	# Chỉ xoá ảnh khi mọi thứ đạt
	[ "$UPDATE" = 1 ] || echo "Tất cả đạt."
fi
exit "$fail"
