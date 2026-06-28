from abc import ABC, abstractmethod

class Equipment(ABC):
    """Lớp trang bị cơ bản - Không cho phép tạo instance trực tiếp"""
    
    @abstractmethod
    def calculate_total_damage(self):
        """Ép buộc tất cả các lớp con phải ghi đè"""
        pass

class Weapon(Equipment):
    def __init__(self, name: str, base_damage: int, upgrade_level: int = 0):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp giữa các trang bị!")
        
        new_name = f"Fusion({self.name} + {other.name})"
        new_upgrade_level = self.upgrade_level + other.upgrade_level
        
        new_base_damage = self.base_damage + other.base_damage
        
        return Weapon(new_name, new_base_damage, new_upgrade_level)

class MagicMixin:
    def __init__(self, magic_power: int):
        self.magic_power = magic_power

    def cast_glow(self):
        return f"✨ Vũ khí '{self.magic_power}' đang phát sáng hào quang ma thuật! ✨"

class MagicSword(Weapon, MagicMixin):
    def __init__(self, name: str, base_damage: int, upgrade_level: int, magic_power: int):
        # Gọi tường minh để đảm bảo không bị mất thuộc tính do cấu trúc tham số khác nhau
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        # Công thức: base_damage + (upgrade_level * 10) + magic_power
        return Weapon.calculate_total_damage(self) + self.magic_power

def input_positive_int(prompt: str, allow_zero: bool = False) -> int:
    while True:
        try:
            value = int(input(prompt))
            if allow_zero and value >= 0:
                return value
            elif not allow_zero and value > 0:
                return value
            print("Giá trị phải lớn hơn 0!")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

inventory = []
def main():
    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
            if not inventory:
                print("Kho vũ khí hiện đang trống.")
                print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
                continue
                
            print(f"{'STT':<5} | {'Tên vũ khí':<30} | {'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}")
            print("-" * 75)
            for idx, item in enumerate(inventory, 1):
                item_type = item.__class__.__name__
                print(f"{idx:<5} | {item.name:<30} | {item_type:<12} | {item.upgrade_level:<5} | {item.calculate_total_damage()}")
                
        elif choice == "2":
            print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
            name = input("Nhập tên vũ khí: ").strip()
            if not name:
                print("Tên vũ khí không được để trống!")
                continue
            base_damage = input_positive_int("Nhập sát thương gốc: ", allow_zero=False)
            upgrade_level = input_positive_int("Nhập cấp cường hóa: ", allow_zero=True)
            
            wp = Weapon(name, base_damage, upgrade_level)
            inventory.append(wp)
            
            print("\n>> Rèn vũ khí vật lý thành công!")
            print(f"Tên vũ khí: {wp.name}")
            print(f"Loại: Weapon | Cấp cường hóa: {wp.upgrade_level} | Sát thương tổng: {wp.calculate_total_damage()}")
            
        elif choice == "3":
            print("\n--- RÈN KIẾM MA THUẬT ---")
            name = input("Nhập tên kiếm ma thuật: ").strip()
            if not name:
                print("Tên vũ khí không được để trống!")
                continue
            base_damage = input_positive_int("Nhập sát thương gốc: ", allow_zero=False)
            upgrade_level = input_positive_int("Nhập cấp cường hóa: ", allow_zero=True)
            magic_power = input_positive_int("Nhập sức mạnh phép thuật: ", allow_zero=False)
            
            ms = MagicSword(name, base_damage, upgrade_level, magic_power)
            inventory.append(ms)
            
            print("\n>> Rèn kiếm ma thuật thành công!")
            print(f"Tên vũ khí: {ms.name}")
            print(f"Loại: MagicSword | Cấp cường hóa: {ms.upgrade_level}")
            print(f"Sát thương gốc: {ms.base_damage} | Sức mạnh phép thuật: {ms.magic_power}")
            print(f"Sát thương tổng: {ms.calculate_total_damage()}")
            
        elif choice == "4":
            print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
            if len(inventory) < 2:
                print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                continue
                
            w1 = inventory[0]
            w2 = inventory[1]
            
            print("Vũ khí thứ nhất:")
            print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage()}\n")
            print("Vũ khí thứ hai:")
            print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage()}\n")
            
            try:
                if w1 > w2:
                    print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
                elif w2 > w1:
                    print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
                else:
                    print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")
            except TypeError as e:
                print(e)
                
        elif choice == "5":
            print("\n--- DUNG HỢP VŨ KHÍ ---")
            if len(inventory) < 2:
                print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                continue
                
            print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
            w1 = inventory[0]
            w2 = inventory[1]
            
            print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương: {w1.calculate_total_damage()}")
            print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương: {w2.calculate_total_damage() if w2.__class__.__name__ == 'Weapon' else w2.base_damage} (base_damage)")
            
            try:
                new_weapon = w1 + w2
                
                inventory.pop(0)
                inventory.pop(0)
                
                inventory.insert(0, new_weapon)
                
                print("\n>> Dung hợp vũ khí thành công!")
                print(f"Đã xóa khỏi kho: {w1.name}")
                print(f"Đã xóa khỏi kho: {w2.name}\n")
                print(f"Vũ khí mới: {new_weapon.name}")
                print(f"Loại: {new_weapon.__class__.__name__}")
                print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
                print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")
            except TypeError as e:
                print(e)
                
        elif choice == "6":
            print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    try:
        pass
    except TypeError:
        print("Hệ thống bảo vệ kiến trúc cơ sở hoạt động tốt.")
        
    main()