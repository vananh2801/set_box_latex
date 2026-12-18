## Purpose

Mô tả hợp đồng công khai của gói `set_box.sty`: lệnh áp khung cho theorem/environment, cấu hình màu và ẩn/hiện khung, các kiểu dựng sẵn, và cách người dùng khai báo kiểu khung riêng. Hợp đồng này phải không đổi qua các lần refactor nội bộ.

## ADDED Requirements

### Requirement: Áp khung cho theorem
Gói SHALL cung cấp `\setTheoBox{<tên>}{<kiểu>}` (có đánh số) và `\setTheoBox*{<tên>}{<kiểu>}` (không đánh số) để áp khung cho theorem hoặc environment đã khai báo bằng `ntheorem`.

#### Scenario: Khung có đánh số
- **WHEN** người dùng gọi `\setTheoBox{dn}{2}` rồi dùng `\begin{dn}[Tên]...\end{dn}`
- **THEN** nội dung hiển thị trong khung kiểu 2, tiêu đề kèm số thứ tự và tiêu đề phụ

#### Scenario: Khung không đánh số
- **WHEN** người dùng gọi `\setTheoBox*{vd}{4}` rồi dùng `\begin{vd}...\end{vd}`
- **THEN** khung kiểu 4 hiển thị không kèm số; bộ đếm vẫn tăng một lần cho mỗi lượt xuất hiện để phục vụ ẩn theo số thứ tự

### Requirement: Kiểu dựng sẵn 0 đến 34
Gói SHALL giữ nguyên 35 kiểu dựng sẵn đánh số từ 0 đến 34 với cùng hình dạng như phiên bản trước refactor. Kiểu 0 SHALL hiển thị nội dung không có khung.

#### Scenario: Kiểu 0 không khung
- **WHEN** người dùng áp kiểu 0 cho một theorem
- **THEN** tiêu đề hiển thị ở đầu đoạn nội dung và không có khung

#### Scenario: Số kiểu cũ vẫn hợp lệ
- **WHEN** tài liệu cũ dùng một số kiểu bất kỳ từ 0 đến 34
- **THEN** kết quả hiển thị giống hệt phiên bản trước refactor

### Requirement: Cấu hình màu khung
Gói SHALL cung cấp các lệnh đặt màu khung, màu nền và màu nền tiêu đề cho từng environment, và SHALL dùng màu mặc định khi người dùng chưa đặt.

#### Scenario: Đặt màu riêng
- **WHEN** người dùng đặt màu khung và màu nền cho một environment
- **THEN** khung của environment đó hiển thị đúng màu đã đặt

#### Scenario: Màu mặc định
- **WHEN** người dùng chưa đặt màu cho một environment
- **THEN** khung dùng bộ màu mặc định của gói

### Requirement: Ẩn khung khi lồng trong tcolorbox khác
Gói SHALL cho phép bật hoặc tắt việc ẩn khung của từng environment khi nó nằm bên trong một `tcolorbox` khác, theo kiểu khung đang dùng.

#### Scenario: Khung được ẩn khi lồng
- **WHEN** environment đã bật chế độ ẩn khung được dùng bên trong `tcolorbox`
- **THEN** khung bị bỏ và nội dung hiển thị theo định dạng thay thế của kiểu đó

#### Scenario: Khung giữ nguyên khi chưa bật ẩn
- **WHEN** chế độ ẩn khung chưa bật và environment nằm trong `tcolorbox`
- **THEN** khung vẫn hiển thị như bình thường

### Requirement: Ẩn môi trường
Gói SHALL cung cấp lệnh ẩn nội dung của một environment theo cờ do người dùng đặt.

#### Scenario: Môi trường bị ẩn
- **WHEN** người dùng bật cờ ẩn cho một environment
- **THEN** nội dung environment đó không hiển thị trong PDF; lượt bị ẩn vẫn tăng bộ đếm đúng một lần, giữ nguyên chỉ số của các lượt sau

#### Scenario: Ẩn theo thứ tự với khung không hiện số
- **WHEN** người dùng áp `\setTheoBox*{vd}{4}` và `\setboxHide[2,3]{vd}` rồi dùng môi trường bốn lần
- **THEN** chỉ lần 1 và 4 hiện nội dung, không hiện số trên tiêu đề, bộ đếm đạt 4

#### Scenario: Môi trường dùng chung bộ đếm
- **WHEN** môi trường được khai báo dùng chung bộ đếm qua `\newtheorem{vd}[dn]{Ví dụ}`, áp khung có hoặc không có dấu `*`, rồi ẩn theo danh sách
- **THEN** lệnh ẩn tra đúng bộ đếm `dn`, không đọc bộ đếm không tồn tại mang tên `vd`, và các lượt ẩn vẫn được tính

### Requirement: Kiểu khung do người dùng khai báo
Người dùng SHALL có thể khai báo kiểu khung riêng bằng macro định nghĩa `\sb@begin`, `\sb@end`, `\sb@beginbox`, `\endbox` và nhánh thay thế dưới `\ifsb@InTcolorbox` / `\Ifsb@hideboxInTcb`, rồi truyền macro đó vào `\setTheoBox`. Gói SHALL giữ nguyên các macro đọc: `\sb@labelthm`, `\sb@Currentlabel`, `\sb@sublabelthm`, `\sb@sublabelthmBracket`, `\sb@labelthmshort`, `\sb@labelthmfull`, `\sb@labelthmshortDot`, `\sb@labelthmfullDot`, `\sb@colback`, `\sb@colframe`, `\sb@colbacktitle`.

#### Scenario: Kiểu riêng theo cấu trúc chuẩn của HDSD
- **WHEN** người dùng khai báo kiểu riêng đúng cấu trúc chuẩn trong HDSD và gọi `\setTheoBox{dn}{\kieucuatoi}`
- **THEN** theorem hiển thị với khung do người dùng định nghĩa, kể cả khi lồng trong `tcolorbox`

#### Scenario: `\bgBOXnew` vẫn dùng được
- **WHEN** người dùng áp `\bgBOXnew` làm kiểu khung
- **THEN** kết quả hiển thị giống phiên bản trước refactor

### Requirement: Đầu ra giống từng pixel
Mọi thay đổi nội bộ của `set_box.sty` SHALL cho PDF giống từng pixel với phiên bản gốc trên bộ test hồi quy, gồm cả 35 kiểu, có và không đánh số, trong và ngoài `tcolorbox`, có ẩn khung và lồng nhau.

#### Scenario: So sánh pixel đạt
- **WHEN** biên dịch bộ test hồi quy bằng bản mới và so sánh từng trang với baseline
- **THEN** không có trang nào khác biệt dù chỉ một pixel

#### Scenario: Tài liệu mẫu vẫn khớp
- **WHEN** biên dịch `example.tex` và `HDSD.tex` bằng bản mới
- **THEN** các trang giống từng pixel với PDF baseline được dựng từ bản gốc

### Requirement: Một file phân phối
Gói SHALL được phân phối dưới dạng một file duy nhất `set_box.sty`, và SHALL tiếp tục tương thích khi nạp sau `ex_test.sty` và `ntheorem.sty`.

#### Scenario: Chỉ cần chép một file
- **WHEN** người dùng chép riêng `set_box.sty` cạnh tài liệu
- **THEN** tài liệu biên dịch thành công mà không cần file `.sty` phụ nào của `set_box`
