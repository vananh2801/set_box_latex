# Tasks

## 1. Lưới an toàn pixel

- [x] 1.1 Tạo `tests/` với tài liệu test phủ 35 kiểu × {đánh số, không} × {ngoài, trong tcolorbox} × {hiện, ẩn khung} × lồng; kiểm tra bằng việc biên dịch bằng `pdflatex` không lỗi
- [x] 1.2 Viết script biên dịch và so sánh từng trang bằng `pdftoppm` (độ phân giải cố định); kiểm tra bằng cách đổi cố ý một màu và thấy script báo khác biệt
- [x] 1.3 Sinh baseline từ commit gốc cho bộ test, `example.tex`, `HDSD.tex`; kiểm tra chạy lại trên code chưa sửa cho kết quả giống 100%

## 2. Cơ chế đăng ký kiểu

- [x] 2.1 Thêm `\sb@registerStyle` và macro sinh khối `\ifsb@InTcolorbox` chung (nhận nhánh ẩn khung làm tham số); kiểm tra bằng bộ test vẫn giống pixel
- [x] 2.2 Chuyển kiểu 0–3 sang cơ chế mới, đặt tên có chú thích; kiểm tra so pixel đạt
- [x] 2.3 Chuyển kiểu 4–12; kiểm tra so pixel đạt
- [x] 2.4 Chuyển kiểu 13–22; kiểm tra so pixel đạt
- [x] 2.5 Chuyển kiểu 23–34 và `\bgBOXnew`; kiểm tra so pixel đạt, xoá `\ifcase` cũ
- [x] 2.6 Tách tuỳ chọn tcolorbox trùng khớp từng chữ sang style dùng chung; kiểm tra so pixel đạt

## 3. API và cấu trúc file

- [x] 3.1 Gộp `\@setTheoBoxStar` và `\@setTheoBoxNoStar` vào một thân chung; kiểm tra so pixel đạt và `\setTheoBox`/`\setTheoBox*` vẫn hoạt động theo HDSD
- [x] 3.2 Kiểm tra kiểu người dùng tự khai báo theo cấu trúc chuẩn của HDSD (thêm ca test), và `\setboxColframe/Colback/Colbacktitle`, `\showboxInTcb`, ẩn môi trường vẫn đúng
- [x] 3.3 Dọn vùng vá `ex_test`, sắp xếp file thành các vùng có banner, thêm mục lục đầu file; kiểm tra so pixel đạt
- [x] 3.4 Thống nhất comment và tên macro nội bộ (không đổi macro công khai); kiểm tra `grep` các macro `\sb@` trong hợp đồng công khai vẫn tồn tại

- [x] 3.5 Sửa ẩn theo danh sách bằng bộ đếm thực cho cả bản `*` và thường, kể cả bộ đếm dùng chung; thêm test nội dung hiện/ẩn và số lượt, giữ bản `*` không hiện số

## 4. Hoàn tất

- [x] 4.1 Chạy toàn bộ so sánh (bộ test, `example`, `HDSD`) lần cuối và xác nhận 0 trang khác biệt
- [x] 4.2 Cập nhật README/HDSD nếu có mô tả cấu trúc file đổi, rồi biên dịch lại HDSD và kiểm tra các trang vẫn giống baseline

## 5. Rút gọn khuôn khai báo kiểu

- [x] 5.1 Thêm helper nhánh ẩn nhận tiêu đề và nội dung cuối; thay các cụm bốn định nghĩa trùng cấu trúc, giữ nhánh đặc biệt; xác nhận 85 trang giống pixel và test ẩn đạt
- [x] 5.2 Thêm helper định nghĩa mở/đóng box có phần chuẩn bị và tùy chọn; chuyển các kiểu có cùng khuôn, giữ thời điểm mở rộng và mã TikZ tại chỗ; xác nhận 85 trang giống pixel và test ẩn đạt
- [x] 5.3 Gom thêm các chuỗi tùy chọn liền nhau trùng nguyên văn thành style dùng chung, giữ thứ tự; xác nhận 85 trang giống pixel
- [x] 5.4 Gom thân các lệnh đặt màu, giữ API và truyền màu ex sang chc; cập nhật mô tả helper trong README, kiểm tra pixel cuối cùng, test ẩn, macro công khai và validate
