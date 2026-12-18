# Design

## Context

Xem proposal.md (Why). Hiện trạng cần nhớ:

- `\sb@applyTheoBox{n}` là một `\ifcase` ~1860 dòng. Mỗi case đặt `\sb@begin`, `\sb@end`, `\sb@beginbox`, `\endbox`, rồi một khối `\ifsb@InTcolorbox \Ifsb@hideboxInTcb ... \fi \fi` mà nội dung **khác nhau theo từng kiểu** (kiểu 1 bỏ hết, kiểu 2 vẫn giữ tiêu đề rút gọn...).
- `\@setTheoBoxStar` / `\@setTheoBoxNoStar` ~105 dòng mỗi bản, khác nhau chủ yếu ở cách hiện số trên tiêu đề.
- Người dùng khai báo kiểu riêng bằng macro tự `\def` các macro ở trên (HDSD, mục "Khai báo kiểu khung cá nhân"); kiểu được truyền vào `\setTheoBox` dưới dạng số hoặc macro.
- Không có test hồi quy. Chuẩn chất lượng: PDF giống từng pixel (xem spec `set-box-style-api`).

## Goals / Non-Goals

**Goals:**
- Giảm lặp lại bằng cơ chế đăng ký kiểu, mỗi kiểu chỉ chứa phần khác biệt.
- Một thân chung cho `\setTheoBox` và `\setTheoBox*`.
- Giữ một file; cấu trúc theo vùng có mục lục.
- Có lưới an toàn pixel trước khi sửa.

**Non-Goals:**
- Không đổi hình dạng, kích thước, khoảng cách của bất kỳ kiểu nào.
- Không thêm kiểu mới, không đổi API người dùng, không đổi tên macro `\sb@…` trong hợp đồng công khai.
- Không sửa `ex_test.sty` (bản vendor), chỉ dọn phần vá trong `set_box.sty`.

## Decisions

1. **Lưới an toàn trước, refactor sau.** Dựng `tests/` gồm tài liệu test phủ 35 kiểu × {đánh số, không đánh số} × {ngoài, trong tcolorbox} × {hiện, ẩn khung} × lồng + `example.tex` + `HDSD.tex`; script biên dịch bằng `pdflatex` và so sánh từng trang bằng `pdftoppm -r` cố định rồi so byte ảnh. Baseline được sinh từ commit gốc và lưu cùng test. Thay thế đã cân nhắc: chỉ so `example`/`HDSD` (không phủ đủ tổ hợp) hoặc so metric `.log` (không bắt lỗi hình).
2. **`\sb@registerStyle` kiểu "đăng ký theo tên số".** Mỗi kiểu được khai báo bằng một macro `\sb@style@<n>` đặt đủ bốn macro, kèm nhánh ẩn khung. `\sb@applyTheoBox{n}` chỉ gọi `\csname sb@style@n\endcsname`. Khối `\ifsb@InTcolorbox` được sinh bởi một macro chung nhận "nhánh ẩn khung" làm tham số, vì nhánh này khác nhau theo kiểu. Thay thế: giữ `\ifcase` và chỉ tách tuỳ chọn tcolorbox (ít rủi ro hơn nhưng không giải quyết được độ dài).
3. **Macro dùng chung cho tuỳ chọn tcolorbox phổ biến** (`resetlist, breakable, enhanced, boxrule=0.4mm, arc=6pt...`) bằng `\tcbset{sb@base/.style=...}`; chỉ dùng khi giá trị trùng khớp từng chữ, tránh thay đổi thứ tự tuỳ chọn làm đổi kết quả.
4. **Dùng `\def` và giữ thời điểm mở rộng.** Không đổi `\def` thành `\edef`/`\xdef` nếu bản gốc không dùng; các macro dùng `\sb@labelthmshort`, `\sb@titleWidth`... phải được mở rộng ở cùng thời điểm như cũ.
5. **Gộp Star/NoStar** thành `\sb@setTheoBoxImpl{<có đánh số?>}{<tên>}{<kiểu>}`; hai lệnh công khai chỉ là lớp mỏng. Cả hai bản vẫn tăng bộ đếm; chỉ khác nhãn hiển thị và xử lý khoảng trắng.
6. **Kiểu của người dùng giữ nguyên cơ chế cũ** (macro tự `\def`). `\sb@applyTheoBox` vẫn chấp nhận cả số lẫn macro (giữ lệnh kiểm tra "số hay command").
7. **Ẩn theo bộ đếm thực.** Tra bộ đếm bằng `\getcountername` thay vì giả định bộ đếm trùng tên môi trường. Bản `*` vẫn đếm mỗi lượt, kể cả lượt ẩn, nhưng không in số. Sửa lỗi dùng chung bộ đếm theo yêu cầu người dùng; các bộ test pixel hiện hữu phải giữ nguyên, bổ sung test hành vi riêng cho lỗi này.
8. **Một file, chia vùng bằng banner** (`%%%%% ===== <Tên vùng> =====`) và mục lục ở đầu file: tương thích gói ngoài → màu/cờ → vá `ex_test` → đăng ký kiểu → API → tiện ích.

9. **Helper nội bộ cho khuôn lặp.** `\sb@hidePlain{<tiêu đề>}{<cuối>}` chỉ thay bốn định nghĩa trùng cấu trúc; giữ nguyên các nhánh đặc biệt (ví dụ kiểu 2). `\sb@defineBox{<chuẩn bị>}{<tùy chọn>}` sinh `\sb@beginbox` và `\endbox` bằng `\def`, giữ thời điểm thực thi phần chuẩn bị và mở rộng màu/nhãn. Mã TikZ nằm tại từng kiểu, không đưa vào một ngôn ngữ cấu hình mới.
10. **Chỉ gom tùy chọn liền nhau trùng nguyên văn.** Style chung thay đúng vị trí của chuỗi cũ, không đổi thứ tự; các chuỗi khác nhau giữ riêng. Các lệnh màu công khai gọi helper có tham số loại màu, giữ nguyên phép `\edef` và việc truyền màu từ `ex` sang `chc`.
11. **Kiểm chứng từng đợt.** Giữ nguyên baseline 85 trang và test hành vi ẩn theo bộ đếm; không cập nhật baseline để chấp nhận sai khác. Dùng ký tự Tab thật, độ rộng hiển thị 4 cột; tránh format lại các vùng không liên quan.

## Risks / Trade-offs

- [Nhánh ẩn khung khác nhau theo kiểu, gộp sai sẽ đổi kết quả] → Nhánh ẩn là tham số theo kiểu; test có cả ca "ẩn khung".
- [Khác biệt do thứ tự mở rộng macro/`\csname`] → Chuyển từng đợt nhỏ (vài kiểu mỗi lần) và so pixel sau mỗi đợt.
- [Sai khác dưới ngưỡng thị giác nhưng khác pixel] → Yêu cầu bằng nhau tuyệt đối, không dùng ngưỡng.
- [PDF có metadata ngày/ID khác nhau] → So ảnh raster, không so byte PDF; cố định cấu hình `pdftoppm`.
- [Phụ thuộc vào cấu trúc nội bộ của `ex_test`] → Không đổi phần vá, chỉ dọn comment và vị trí.

## Migration Plan

1. Tạo test và baseline từ commit gốc, kiểm tra script bắt được thay đổi cố ý.
2. Thêm `\sb@registerStyle`, chuyển thử 3–4 kiểu, so pixel.
3. Chuyển dần các kiểu còn lại theo từng đợt, so pixel mỗi đợt.
4. Gộp Star/NoStar, dọn vùng vá `ex_test`, sắp xếp file, thêm mục lục.
5. Chạy đủ `HDSD`, `example` và bộ test; cập nhật HDSD nếu cần. Rollback bằng `git revert` từng đợt vì mỗi đợt là một commit.
