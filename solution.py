from typing import Optional, List


class ListNode:
    """Реализация ноды односвязного списка"""
    
    def __init__(self, value: int = 0, next_node: Optional['ListNode'] = None) -> None:
        self.value: int = value
        self.next: Optional['ListNode'] = next_node


class LinkedList:
    
    def __init__(self) -> None:
        self.head: Optional[ListNode] = None
        self.size: int = 0
    
    def append(self, value: int) -> None:
        
        new_node = ListNode(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1
    
    def is_symmetric(self) -> bool:
        
        if self.head is None or self.size == 0:
            return True
        
        if self.size == 1:
            return True
        
        slow: Optional[ListNode] = self.head
        fast: Optional[ListNode] = self.head
        
        while fast is not None and fast.next is not None:
            slow = slow.next if slow else None
            fast = fast.next.next if fast and fast.next else None
        
        second_half: Optional[ListNode] = self._reverse_list(slow)
        
        first_half: Optional[ListNode] = self.head
        result: bool = True
        
        while second_half is not None:
            if first_half.value != second_half.value:
                result = False
                break
            first_half = first_half.next
            second_half = second_half.next
        
        self._reverse_list(slow)
        
        return result
    
    def _reverse_list(self, start_node: Optional[ListNode]) -> Optional[ListNode]:
        
        prev: Optional[ListNode] = None
        current: Optional[ListNode] = start_node
        
        while current is not None:
            next_node: Optional[ListNode] = current.next
            current.next = prev
            prev = current
            current = next_node
        
        return prev
    
    def to_list(self) -> List[int]:
        
        result: List[int] = []
        current: Optional[ListNode] = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result


def read_numbers_from_file(filename: str) -> LinkedList:
    linked_list = LinkedList()
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                
                parts = line.split()
                for part in parts:
                    try:
                        num = int(part)
                        if num > 0:  
                            linked_list.append(num)
                        else:
                            raise ValueError(f"Число {num} не является натуральным")
                    except ValueError as e:
                        if "natural" in str(e):
                            raise
                        raise ValueError(f"Не удалось преобразовать '{part}' в число")
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл '{filename}' не найден")
    
    return linked_list


def check_symmetry(filename: str) -> bool:
    """
    Проверка 
 
    """
    linked_list = read_numbers_from_file(filename)
    return linked_list.is_symmetric()


def main() -> None:

    import sys
    
    if len(sys.argv) < 2:
        raise Exception("Некорректный запрос")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    try:
        is_symmetric = check_symmetry(filename)
        linked_list = read_numbers_from_file(filename)
        numbers = linked_list.to_list()
        
        print(f"Список: {' '.join(map(str, numbers))}")
        if is_symmetric:
            print("Список симметричен")
        else:
            print("Список не симметричен")
    except Exception as e:
        raise Exception(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
