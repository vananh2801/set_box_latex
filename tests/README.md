# Kiểm tra set_box

Chạy từ thư mục dự án, cần TeX Live (`pdflatex`), Poppler (`pdftoppm`,
`pdftotext`) và Python 3:

```sh
bash tests/compare.sh
python3 tests/check-hide.py
python3 tests/check-guide-examples.py
```

`compare.sh` biên dịch hai lượt, cố định seed PGF bằng 1 rồi raster PDF ở
100 DPI. MD5 của từng ảnh PPM phải trùng hoàn toàn với baseline; không dùng
ngưỡng sai khác. Kết quả và ảnh được giữ ở `tests/out/` (không đưa vào Git).

- `regress.tex`: 63 trang, các kiểu 0–34 và kiểu dự phòng 35; có/không hiện số,
  ngoài/trong tcolorbox, ẩn khung, lồng, danh sách, lời giải, màu và ẩn nội dung.
- `compat.tex`: 1 trang, kiểu riêng theo HDSD với bản `*`, màu riêng, chuyển
  ẩn/hiện khung và ẩn nội dung theo lượt. Các khẳng định trong phần khai báo
  kiểm tra đủ ba kênh màu được truyền từ `ex` sang `chc`, cùng việc giá trị
  macro màu được lưu tại thời điểm gọi lệnh; chúng không tạo nội dung PDF.
- `example.tex`: 4 trang; `HDSD.tex`: 17 trang.

Baseline của `regress`, `compat` và `example` được dựng bằng `set_box.sty`
gốc ở commit `ff04970`, không lấy kết quả của bản refactor làm chuẩn.
Baseline `HDSD.md5` được cập nhật khi rà soát tài liệu ngày 18/12/2026 để
phản ánh các ví dụ registry/helper, cú pháp có dấu `*` và giải thích bộ đếm
mới; PDF 17 trang đã được biên dịch và kiểm tra bố cục trước khi cập nhật.
Các trang danh mục 35 kiểu khung vẫn giữ nguyên. Không dùng
`compare.sh --update` để chấp nhận sai khác ngoài các sửa đổi có chủ đích
đã được kiểm tra; ba baseline hồi quy còn lại phải giữ bản gốc.

`hide.tex` kiểm tra hành vi sửa lỗi bằng các khẳng định trong TeX: nội dung
cần ẩn mà bị chạy sẽ gây lỗi biên dịch; các bộ đếm phải tăng đúng một lần mỗi
lượt, kể cả lượt ẩn. Script còn kiểm tra nội dung cần hiện trong PDF. Bộ test
này bao gồm bộ đếm riêng/chung, bản có/không hiện số, đổi danh sách, khoảng
số, đặt lại bộ đếm, ẩn hết và môi trường lồng. Bản gốc `ff04970` không vượt
qua test dùng chung bộ đếm (`Missing number`); đây là lỗi được sửa riêng,
không thay baseline pixel hiện hữu.

Có thể truyền thư mục chứa phiên bản gói khác để đối chứng:

```sh
python3 tests/check-hide.py /duong/dan/thu-muc-chua-goi
```

`check-guide-examples.py` lấy mã trực tiếp từ các khối `verbatim` của
`HDSD.tex`, biên dịch hai ví dụ tài liệu hoàn chỉnh, thử bản sao kiểu
`bgBOXnew` với tên mới và kiểm tra ví dụ ẩn nhận xét thứ 2–3. Kiểm tra này
bắt được lỗi cú pháp trong đoạn mã minh họa vốn chỉ được in ra khi biên
dịch PDF hướng dẫn.
