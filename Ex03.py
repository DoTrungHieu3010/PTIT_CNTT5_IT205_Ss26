from abc import ABC, abstractmethod
class Champion(ABC):
    """
    Lớp cơ sở trừu tượng đại diện cho một quân cờ (Champion) trong game.
    Ngăn chặn việc tạo thực thể trực tiếp từ lớp này.
    """
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int):
        self.champion_id = champion_id
        self.name = name
        
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self) -> float:
        """Phương thức trừu tượng tính sát thương kỹ năng, bắt buộc lớp con ghi đè."""
        pass

    def get_combat_power(self) -> float:
        """Tính điểm chiến lực tổng hợp: HP + (Sát thương kỹ năng * 1.5)"""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng dồn điểm chiến lực hoặc cộng với số tổng."""
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        """Hỗ trợ toán tử cộng đảo ngược (đặc biệt hữu ích khi dùng hàm sum() bắt đầu từ 0)."""
        return self.__add__(other)

    def __gt__(self, other) -> bool:
        """Nạp chồng toán tử > để so sánh điểm chiến lực giữa 2 quân cờ."""
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()
        return NotImplemented

class Warrior(Champion):
    """Lớp con Chiến binh - Thiên về phòng thủ và giáp trâu."""
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, shield_bonus: int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng = base_atk * 2 + shield_bonus"""
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    """Lớp con Pháp sư - Thiên về sức mạnh phép thuật diện rộng."""
    def __init__(self, champion_id: str, name: str, base_hp: int, base_atk: int, ability_power: float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        """Sát thương kỹ năng = base_atk * ability_power"""
        return self.base_atk * self.ability_power

def input_int(prompt: str) -> int:
    """Hàm nhập số nguyên an toàn, chống bẫy crash chữ."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số nguyên hợp lệ!")

def input_float(prompt: str) -> float:
    """Hàm nhập số thực an toàn, chống bẫy crash chữ."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Lỗi: Vui lòng nhập vào một số thực hợp lệ!")

champion_pool = {
    "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.667) # Thiết lập AP để ra kết quả tiệm cận ~1800 chiến lực mẫu
}

def show_champion_pool():
    """Chức năng 1: Hiển thị danh sách bể tướng."""
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<8} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<14} | {'Chiến lực'}")
    print("-" * 85)
    for c_id, c in champion_pool.items():
        role = "Warrior" if isinstance(c, Warrior) else "Mage"
        unique_stat = f"Armor: {c.shield_bonus}" if role == "Warrior" else f"AP: {c.ability_power:.1f}"
        print(f"{c.champion_id:<8} | {c.name:<18} | {role:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {unique_stat:<14} | {int(c.get_combat_power())}")
    print("-" * 85)

def create_new_champion():
    """Chức năng 2: Thêm quân cờ mới vào hệ thống."""
    print("\n--- TẠO TƯỚNG MỚI ---")
    print("1. Hệ Warrior (Chiến binh)")
    print("2. Hệ Mage (Pháp sư)")
    choice = input("Chọn hệ tướng (1-2): ").strip()
    
    if choice not in ["1", "2"]:
        print("Lựa chọn hệ tướng không hợp lệ!")
        return

    c_id = input("Nhập mã tướng: ").strip().upper()
    
    if c_id in champion_pool:
        print(f"Thất bại: Mã tướng [{c_id}] đã tồn tại trong bể tướng!")
        return

    name = input("Nhập tên tướng: ").strip()
    hp = input_int("Nhập HP: ")
    atk = input_int("Nhập ATK: ")

    if choice == "1":
        armor = input_int("Nhập Armor: ")
        new_champ = Warrior(c_id, name, hp, atk, armor)
        champion_pool[c_id] = new_champ
        print(f"\nThêm tướng Warrior thành công!")
    else:
        ap = input_float("Nhập Hệ số phép thuật (AP): ")
        new_champ = Mage(c_id, name, hp, atk, ap)
        champion_pool[c_id] = new_champ
        print(f"\nThêm tướng Mage thành công!")

    print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {int(new_champ.get_combat_power())}")

def compare_champions():
    """Chức năng 3: So sánh sức mạnh 2 quân cờ."""
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
    id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

    # Bẫy dữ liệu số 3: Kiểm tra mã tồn tại
    if id1 not in champion_pool:
        print(f"Mã tướng [{id1}] không hợp lệ hoặc không tồn tại!")
        return
    if id2 not in champion_pool:
        print(f"Mã tướng [{id2}] không hợp lệ hoặc không tồn tại!")
        return

    c1 = champion_pool[id1]
    c2 = champion_pool[id2]

    role1 = "Warrior" if isinstance(c1, Warrior) else "Mage"
    role2 = "Warrior" if isinstance(c2, Warrior) else "Mage"

    print("\nThông tin so sánh:")
    print(f"{c1.champion_id} - {c1.name} | Hệ: {role1:<7} | Chiến lực: {int(c1.get_combat_power())}")
    print(f"{c2.champion_id} - {c2.name} | Hệ: {role2:<7} | Chiến lực: {int(c2.get_combat_power())}")

    if c1 > c2:
        print(f"Kết quả: {c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
    elif c2 > c1:
        print(f"Kết quả: {c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
    else:
        print(f"Kết quả: Cả hai tướng có sức mạnh chiến lực ngang bằng nhau.")

def calculate_team_power():
    """Chức năng 4: Tính tổng chiến lực đội hình ra sân."""
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    raw_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    
    # Tách chuỗi và làm sạch khoảng trắng
    id_list = [token.strip().upper() for token in raw_input.split(",") if token.strip()]
    
    if not id_list:
        print("Danh sách nhập vào trống!")
        return

    team_champions = []
    print("\nDanh sách đội hình:")
    stt = 1
    
    for c_id in id_list:
        if c_id not in champion_pool:
            print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")
            continue
        
        champ = champion_pool[c_id]
        team_champions.append(champ)
        print(f"{stt}. {champ.champion_id} - {champ.name} | Chiến lực: {int(champ.get_combat_power())}")
        stt += 1

    if not team_champions:
        print("Không có quân cờ hợp lệ nào trong đội hình để tính điểm!")
        return

    total_power = sum(team_champions)
    print(f"Tổng chiến lực đội hình: {int(total_power)}")

def main():
    while True:
        print("\n" + "="*20 + " RIKKEI RPG AUTO-BATTLER " + "="*20)
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh sức mạnh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        print("=" * 65)
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            show_champion_pool()
        elif choice == "2":
            create_new_champion()
        elif choice == "3":
            compare_champions()
        elif choice == "4":
            calculate_team_power()
        elif choice == "5":
            print("\nCảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    try:
        pass
    except TypeError as e:
        print(f"Hệ thống bảo mật chặn thành công việc tạo lớp Champion trực tiếp: {e}")

    main()