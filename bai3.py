from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        
        if base_hp > 0:
            self.base_hp = base_hp
        else:
            self.base_hp = 100
            
        if base_atk > 0:
            self.base_atk = base_atk
        else:
            self.base_atk = 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if type(other) == int or type(other) == float:
            return self.get_combat_power() + other
        return self.get_combat_power() + other.get_combat_power()

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def main():
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
    }

    while True:
        print("\n===== RIKKEI RPG - AUTO-BATTLER MANAGER =====")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
                print(f"{'Mã':<7} | {'Tên tướng':<20} | {'Hệ':<10} | {'HP':<6} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
                print("-" * 85)
                for champ in champion_pool.values():
                    he = ""
                    chi_so = ""
                    if type(champ) == Warrior:
                        he = "Warrior"
                        chi_so = f"Armor: {champ.shield_bonus}"
                    elif type(champ) == Mage:
                        he = "Mage"
                        chi_so = f"AP: {champ.ability_power}"
                        
                    print(f"{champ.champion_id:<7} | {champ.name:<20} | {he:<10} | {champ.base_hp:<6} | {champ.base_atk:<5} | {chi_so:<15} | {int(champ.get_combat_power())}")
                print("-" * 85)
                
            case "2":
                print("\n--- TẠO TƯỚNG MỚI ---")
                champ_id = input("Nhập mã tướng: ").strip().upper()
                
                if champ_id in champion_pool:
                    print("Lỗi: Mã tướng đã tồn tại trong hệ thống!")
                    continue
                    
                champ_name = input("Nhập tên tướng: ").strip()
                
                try:
                    hp = int(input("Nhập HP: "))
                    atk = int(input("Nhập ATK: "))
                    
                    sys_type = input("Chọn Hệ (1 - Warrior, 2 - Mage): ").strip()
                    if sys_type == "1":
                        armor = int(input("Nhập Armor: "))
                        new_champ = Warrior(champ_id, champ_name, hp, atk, armor)
                        champion_pool[champ_id] = new_champ
                        print("\nThêm tướng Warrior thành công!")
                        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {int(new_champ.get_combat_power())}")
                    elif sys_type == "2":
                        ap = float(input("Nhập Ability Power (Hệ số SMPT): "))
                        new_champ = Mage(champ_id, champ_name, hp, atk, ap)
                        champion_pool[champ_id] = new_champ
                        print("\nThêm tướng Mage thành công!")
                        print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {int(new_champ.get_combat_power())}")
                    else:
                        print("Lựa chọn hệ không hợp lệ. Hủy tạo tướng.")
                except ValueError:
                    print("Lỗi: Vui lòng nhập đúng định dạng số.")

            case "3":
                print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
                id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
                id2 = input("Nhập mã tướng thứ hai: ").strip().upper()
                
                if id1 not in champion_pool:
                    print(f"Mã tướng {id1} không hợp lệ, bỏ qua!")
                    continue
                if id2 not in champion_pool:
                    print(f"Mã tướng {id2} không hợp lệ, bỏ qua!")
                    continue
                    
                champ1 = champion_pool[id1]
                champ2 = champion_pool[id2]
                
                he1 = "Warrior" if type(champ1) == Warrior else "Mage"
                he2 = "Warrior" if type(champ2) == Warrior else "Mage"
                
                print("\nThông tin so sánh:")
                print(f"{champ1.champion_id} - {champ1.name} | Hệ: {he1} | Chiến lực: {int(champ1.get_combat_power())}")
                print(f"{champ2.champion_id} - {champ2.name} | Hệ: {he2} | Chiến lực: {int(champ2.get_combat_power())}")
                
                if champ1 > champ2:
                    print(f"Kết quả: {champ1.champion_id} - {champ1.name} mạnh hơn {champ2.champion_id} - {champ2.name}.")
                elif champ2 > champ1:
                    print(f"Kết quả: {champ2.champion_id} - {champ2.name} mạnh hơn {champ1.champion_id} - {champ1.name}.")
                else:
                    print("Kết quả: 2 tướng có sức mạnh ngang nhau.")

            case "4":
                print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
                ids_input = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
                id_list = ids_input.split(',')
                
                total_power = 0
                print("\nDanh sách đội hình:")
                idx = 1
                
                for c_id in id_list:
                    c_id = c_id.strip().upper()
                    if c_id in champion_pool:
                        champ = champion_pool[c_id]
                        print(f"{idx}. {champ.champion_id} - {champ.name} | Chiến lực: {int(champ.get_combat_power())}")
                        total_power = champ + total_power
                        idx += 1
                    else:
                        print(f"Mã tướng {c_id} không hợp lệ, bỏ qua!")
                        
                print(f"Tổng chiến lực đội hình: {int(total_power)}")

            case "5":
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
                
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5.")

if __name__ == "__main__":
    main()