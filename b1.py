# Lỗi ZeroDivisionError: division by zero xảy ra do ở tuyển thủ ShowMaker, chỉ số Deaths (Số lần bị hạ gục) bằng 0. Khi máy tính thực hiện công thức tính KDA, phép chia cho 0 là toán học không hợp lệ nên Python lập tức ném ra ngoại lệ này và dừng chương trình.
# Nếu tạm xóa ShowMaker, khi chạy đến tuyển thủ Chovy, hệ thống sẽ báo lỗi ValueError. Nguyên nhân là do API trả về chuỗi 'ba' dính chữ cái, khiến hàm int('ba') không thể ép kiểu sang số nguyên được.
# Cách đặt tên biến viết tắt như ds, x, n, k, d, a cực kỳ tối nghĩa và vi phạm chuẩn Clean Code. Để code tự giải thích được ý nghĩa, ta nên đổi tên thành các biến rõ ràng: ds -> player_list, x -> player, n -> name, k -> kills, d -> deaths, a -> assists.
# Việc tách công thức tính KDA ra thành hàm calculate_kda() riêng biệt tuân thủ nguyên tắc DRY, giúp ta không phải viết đi viết lại công thức ở nhiều nơi, dễ dàng nâng cấp logic (ví dụ sau này đổi công thức tính) và giúp code trong vòng lặp chính ngắn gọn, dễ đọc hơn.

def calculate_kda(kills, deaths, assists):
# Ép kiểu dữ liệu sang số nguyên trước khi tính toán
    k_int = int(kills)
    d_int = int(deaths)
    a_int = int(assists)

# Bẫy lỗi chia cho 0 trực tiếp bằng câu lệnh if hoặc để try-except bắt ở hàm gọi
    if d_int == 0:
        raise ZeroDivisionError
        
    return (k_int + a_int) / d_int
def process_tournament_kda(player_list):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_list:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]
        
        try:
            # Gọi hàm phụ trợ để tính chỉ số KDA
            kda_score = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda_score:.1f}")
            
        except ZeroDivisionError:
            # Xử lý trường hợp tuyển thủ có số lần chết bằng 0
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            # Xử lý trường hợp dữ liệu API dính chữ lỗi
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
# Dữ liệu thống kê ban đầu từ đề bài
data = [
("Faker", "10", "2", "8"),
("ShowMaker", "15", "0", "10"),
("Chovy", "12", "ba", "5")
]

# Chạy hệ thống thử nghiệm
process_tournament_kda(data)