"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng khách tiêm chờ tiêm của trung tâm VaxPoint.

Khách tiêm đến trước được tiêm trước. Mỗi phần tử trong hàng là mã tiêm chủng (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (khách tiêm sắp được tiêm)
        self.tail = None    # node cuối hàng (khách tiêm vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size = self._size + 1
       
  
        
        """Thêm value vào cuối hàng trong O(1)."""
        # HOAN_THIEN
    

    def dequeue(self):
        if self.size is None :
            raise IndexError("hàng đợi rỗng ")
        
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        # HOAN_THIEN
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size = self._size - 1
        return value
      

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size
        

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Khách tiêm có mã tiêm chủng value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        # TH1: Hàng rỗng
        if self.head is None:
            return False

        # TH2: Khách tiêm ở đầu hàng
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:  # Hàng chỉ có 1 khách tiêm
                self.tail = None
            self._size -= 1
            return True

        # TH3: Khách tiêm ở giữa hoặc cuối hàng
        prev = self.head
        current = self.head.next
        while current is not None:
            if current.value == value:
                prev.next = current.next
                if current == self.tail:  # Khách tiêm rời ở cuối hàng
                    self.tail = prev
                self._size -= 1
                return True
            prev = current
            current = current.next

        # TH4: Không tìm thấy mã tiêm chủng
        return False
