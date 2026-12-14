"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()
        current = self.head

        while current is not None:
            current_code = current.value.split(" - ", 1)[0]
            if current_code == clean_code:
                return f"Bài {clean_code} đã có trong danh sách phát."
            current = current.next

        song = f"{clean_code} - {clean_title}"
        new_node = Node(song)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return f"Đã thêm: {song}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        clean_after_code = after_code.strip().upper()
        clean_code = code.strip().upper()
        clean_title = title.strip()

        current = self.head
        while current is not None:
            current_code = current.value.split(" - ", 1)[0]
            if current_code == clean_code:
                return f"Bài {clean_code} đã có trong danh sách phát."
            current = current.next

        anchor = self.head
        while anchor is not None:
            anchor_code = anchor.value.split(" - ", 1)[0]
            if anchor_code == clean_after_code:
                song = f"{clean_code} - {clean_title}"
                new_node = Node(song)
                # Giữ phần đuôi trước khi nối node mốc sang node mới.
                new_node.next = anchor.next
                anchor.next = new_node
                if self.tail is anchor:
                    self.tail = new_node
                self.size += 1
                return f"Đã chèn: {song} (sau {clean_after_code})"
            anchor = anchor.next

        return f"Không tìm thấy bài {clean_after_code} để chèn sau."

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        clean_code = code.strip().upper()
        previous = None
        current = self.head

        while current is not None:
            current_code = current.value.split(" - ", 1)[0]
            if current_code == clean_code:
                if current is self.head:
                    return f"Bài {clean_code} đã ở đầu danh sách phát."

                # Gỡ node khỏi vị trí cũ; nếu là node cuối thì lùi tail lại.
                previous.next = current.next
                if current is self.tail:
                    self.tail = previous

                # Nối chính node vừa tìm được vào đầu danh sách.
                current.next = self.head
                self.head = current
                return f"Đã đưa lên đầu: {current.value}"

            previous = current
            current = current.next

        return f"Không tìm thấy bài {clean_code} trong danh sách phát."

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current = self.head
        number = 1
        while current is not None:
            lines.append(f"{number}. {current.value}")
            number += 1
            current = current.next
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
