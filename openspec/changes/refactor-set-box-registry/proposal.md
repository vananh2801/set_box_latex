# Proposal

## Why

`set_box.sty` dài ~2500 dòng, trong đó ~1860 dòng (74%) nằm trong một `\ifcase` khổng lồ (`\sb@applyTheoBox`) với 35 kiểu khung lặp lại cùng một khuôn. `\@setTheoBoxStar` và `\@setTheoBoxNoStar` trùng nhau gần hoàn toàn. Kết quả là khó đọc, khó thêm kiểu mới, và sửa một chỗ dễ bỏ sót chỗ khác. Hiện chưa có test hồi quy nên mọi refactor đều rủi ro; cần dựng lưới an toàn trước khi sửa.

## What Changes

- Thay `\ifcase` bằng cơ chế đăng ký kiểu `\sb@registerStyle`: mỗi kiểu dựng sẵn (0–34) chỉ khai báo phần khác biệt (tuỳ chọn tcolorbox, `\sb@begin`/`\sb@end`, nhánh khi ẩn khung); khối `\ifsb@InTcolorbox` chung do cơ chế sinh ra.
- Gộp phần dùng chung của `\setTheoBox` và `\setTheoBox*`; chỉ giữ phần khác biệt ở cách hiện số trên tiêu đề.
- Đặt tên có chú thích cho từng kiểu, thêm mục lục đầu file, chia vùng bằng banner, dọn khu "vá `ex_test`".
- Rút gọn thêm khuôn khai báo kiểu: helper nhánh ẩn, helper dựng box, nhóm tùy chọn trùng nguyên văn và thân chung cho các lệnh đặt màu. Giữ mã vẽ TikZ tại từng kiểu.
- Giữ **một file** `set_box.sty`.
- Dựng bộ test hồi quy trực quan: biên dịch tài liệu mẫu bằng `pdflatex`, so sánh PDF từng trang bằng `pdftoppm`, yêu cầu **giống từng pixel** với bản gốc.
- Sửa lệnh ẩn theo danh sách cho môi trường dùng chung bộ đếm, kể cả `\setTheoBox*`; giữ việc tăng bộ đếm nhưng không hiện số với bản `*` (phạm vi bổ sung được người dùng yêu cầu).
- Không thay đổi hình thức các khung. Không **BREAKING**: API công khai và các macro `\sb@…` mà HDSD hướng dẫn người dùng dùng để khai báo kiểu riêng được giữ nguyên.

## Capabilities

### New Capabilities
- `set-box-style-api`: hợp đồng công khai của gói (lệnh `\setTheoBox`/`\setTheoBox*`, cấu hình màu, ẩn/hiện khung, kiểu 0–34, macro đọc/ghi cho kiểu cá nhân) và yêu cầu hiển thị giống từng pixel trước/sau refactor.

### Modified Capabilities
<!-- Chưa có spec hiện hữu. -->

## Impact

- Code: `set_box.sty` (viết lại nội bộ), thêm thư mục test (tài liệu test + script so sánh pixel).
- Tài liệu: `HDSD.tex`/`HDSD.pdf` chỉ cập nhật nếu tên hoặc cách mô tả có đổi; mục tiêu là không đổi.
- Phụ thuộc: TeX Live (`pdflatex`), `pdftoppm`; `ex_test.sty`, `ntheorem`, `tcolorbox` không đổi.
- Rủi ro chính: khác biệt thời điểm mở rộng macro, nhánh ẩn khung khác nhau theo từng kiểu; giảm thiểu bằng so sánh pixel sau mỗi đợt chuyển.
