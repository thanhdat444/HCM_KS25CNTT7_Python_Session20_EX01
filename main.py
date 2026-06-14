# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

def calculate_kda(kills, deaths, assists):
    """_summary_

    Args:
        kills (_type_): _description_
        deaths (_type_): _description_
        assists (_type_): _description_

    Returns:
        _type_: _description_
    """
    return (int(kills) + int(assists)) / int(deaths)

# Hàm xử lý dồn cục, đặt tên biến kém
def tinh_toan(data_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_stats in data_list:
        name = player_stats[0]
        kills = player_stats[1]
        deaths = player_stats[2]
        assists = player_stats[3]
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print("Tuyển thủ", name, "có chỉ số KDA là:", kda)
        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue
        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        
        

# Chạy hệ thống
tinh_toan(data)