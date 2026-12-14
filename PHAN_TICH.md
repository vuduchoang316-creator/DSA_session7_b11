# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

Mỗi node lưu một chuỗi theo dạng MÃ_BÀI - TÊN_BÀI. Mọi mã bài đầu vào được bỏ khoảng trắng ở hai đầu và chuyển thành chữ hoa; tên bài được bỏ khoảng trắng ở hai đầu.

| Chức năng | Đầu vào | Trường hợp thường | Trường hợp đặc biệt / bẫy |
|---|---|---|---|
| add_song(code, title) | code: str, title: str | Thêm bài vào cuối và trả về “Đã thêm: ZM001 - Bình minh trên phố”. | Nếu mã đã có, không thay đổi danh sách và trả về “Bài ZM001 đã có trong danh sách phát.” |
| insert_after(after_code, code, title) | Ba chuỗi str: mã bài mốc, mã bài mới, tên bài mới | Chèn ngay sau bài mốc và trả về “Đã chèn: ZM004 - Phố cũ (sau ZM001)”. | Bài mới bị trùng thì trả về “Bài ZM004 đã có trong danh sách phát.”; kiểm tra trùng trước khi tìm bài mốc. Không có bài mốc (kể cả danh sách rỗng) thì trả về “Không tìm thấy bài ZM999 để chèn sau.” |
| move_to_top(code) | code: str | Chuyển node tìm được lên đầu, giữ nguyên số bài và trả về “Đã đưa lên đầu: ZM002 - Mưa đêm”. | Nếu bài đã ở đầu, trả về “Bài ZM001 đã ở đầu danh sách phát.” và không đổi danh sách. Nếu không tìm thấy (kể cả danh sách rỗng), trả về “Không tìm thấy bài ZM999 trong danh sách phát.” |
| to_lines() | Không có | Trả về danh sách chuỗi được đánh số theo thứ tự phát, ví dụ: 1. ZM001 - Bình minh trên phố. | Danh sách rỗng thì trả về một dòng: “Danh sách phát đang trống.” |

Sau mỗi thao tác, size phải bằng số node; nếu danh sách không rỗng thì tail là node cuối và tail.next là None. Nếu danh sách rỗng thì cả head và tail đều là None.

## 2. Giải pháp

### 2.1. Chèn sau bài mốc: thứ tự nối liên kết

Trước khi chèn, danh sách có dạng:

anchor → successor → ...

Phải cho node mới giữ liên kết đến phần còn lại trước, rồi mới nối node mốc đến node mới:

new_node.next = anchor.next  
anchor.next = new_node

Kết quả:

anchor → new_node → successor → ...

Nếu gán ngược (anchor.next = new_node trước), liên kết đến successor bị mất. Sau đó gán new_node.next = anchor.next sẽ khiến node mới trỏ vào chính nó:

anchor → new_node ↻  
successor và phần còn lại bị tách khỏi danh sách.

Nếu bài mốc vốn là tail, sau khi chèn phải cập nhật tail = new_node.

### 2.2. Đưa một bài lên đầu

Khi duyệt danh sách liên kết đơn, cần giữ current (node đang xét) và previous (node đứng ngay trước nó), vì chỉ có thể đi theo chiều next. Nếu tìm thấy bài ở đầu thì trả thông báo “đã ở đầu” và không sửa liên kết.

**Bài nằm giữa** — ví dụ chuyển C lên đầu:

Trước:       head → A → B → C → D → None  
Gỡ C:        head → A → B ─────→ D → None  
Nối lên đầu: head → C → A → B → D → None  

Các liên kết cần sửa: B.next = C.next, sau đó C.next = head cũ và head = C. Tail không đổi.

**Bài nằm cuối** — ví dụ chuyển C lên đầu:

Trước:       head → A → B → C → None (tail)  
Gỡ C:        head → A → B → None (tail)  
Nối lên đầu: head → C → A → B → None  

Các liên kết cần sửa: B.next = C.next (đang là None), tail = B, rồi C.next = head cũ và head = C. Dùng lại node C, không tạo node mới và không đổi size.

### 2.3. Bảo toàn cấu trúc

- Khi danh sách rỗng, thêm node đầu tiên phải đặt cả head và tail đến node mới.
- Khi thêm cuối, nối tail.next đến node mới rồi cập nhật tail.
- Chèn sau tail cũng phải cập nhật tail.
- Khi chuyển node cuối lên đầu, phải nối node trước nó đến None và lùi tail về node trước.
- Các thao tác không thành công hoặc bài đã ở đầu không được làm thay đổi danh sách hay size.

## 3. Mã giả

### insert_after(after_code, code, title)

1. Chuẩn hóa after_code, code và title.
2. Duyệt danh sách tìm code. Nếu đã có, trả thông báo mã bị trùng.
3. Duyệt danh sách tìm node có mã after_code.
4. Nếu tìm thấy:
   - Tạo new_node từ code và title.
   - Gán new_node.next = node_mốc.next.
   - Gán node_mốc.next = new_node.
   - Nếu node_mốc là tail thì cập nhật tail = new_node.
   - Tăng size lên 1 và trả thông báo đã chèn.
5. Nếu duyệt hết mà không thấy, trả thông báo không tìm thấy bài mốc.

Kiểm tra mã trùng trước bài mốc để bảo đảm trường hợp vừa trùng mã vừa thiếu bài mốc trả về thông báo trùng như đề yêu cầu.

### move_to_top(code)

1. Chuẩn hóa code.
2. Khởi tạo previous = None và current = head.
3. Duyệt theo next cho đến hết danh sách:
   - Nếu current có mã cần tìm:
     - Nếu current là head, trả thông báo bài đã ở đầu.
     - Gán previous.next = current.next để gỡ node khỏi vị trí cũ.
     - Nếu current là tail thì cập nhật tail = previous.
     - Gán current.next = head cũ, rồi cập nhật head = current.
     - Trả thông báo đã đưa lên đầu.
   - Nếu chưa tìm thấy, cập nhật previous = current và current = current.next.
4. Nếu duyệt hết mà không thấy, trả thông báo không tìm thấy bài.

## 4. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---:|---|
| add_song | O(n) tổng thể; thao tác nối cuối O(1) | Cần duyệt để không thêm mã trùng; khi đã xác nhận mã chưa có, nối bằng tail chỉ tốn O(1). |
| insert_after | O(n) | Kiểm tra mã trùng và tìm bài mốc cần duyệt danh sách; sửa liên kết sau khi tìm thấy tốn O(1). |
| move_to_top | O(n) tổng thể | Tìm node và node đứng trước nó tốn O(n); gỡ node rồi nối lên đầu tốn O(1). |
| to_lines | O(n) | Duyệt tất cả node để tạo các dòng kết quả. |

So với list Python, việc tìm bài vẫn cần O(n) vì phải duyệt theo mã. Điểm khác biệt là khi đã tìm được vị trí, danh sách liên kết chỉ cần đổi một vài liên kết để chèn hoặc chuyển node; list Python thường phải dịch chuyển các phần tử phía sau khi chèn vào giữa hoặc đầu (O(n)). Việc thêm cuối list Python thường là O(1) trung bình; trong bài này, kiểm tra mã trùng vẫn làm add_song có tổng chi phí O(n).
