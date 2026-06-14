# Phân tích lỗi
# 1. Tại sao chương trình in ra lỗi ZeroDivisionError: division by zero?
# Trong danh sách dữ liệu, tuyển thủ "ShowMaker" có số mạng bị hạ gục là "0". Khi vòng lặp chạy đến tuyển
# thủ này, đoạn mã thực hiện ép kiểu int(d) và thực hiện phép toán:KDA = (Kills + Assists) / 0
# Trong toán học và trong hầu hết các ngôn ngữ lập trình, phép chia cho số 0 là không hợp lệ. 
# Python sẽ lập tức ném ra một ngoại lệ ZeroDivisionError. Do không có cơ chế bắt lỗi (try...except), 
# chương trình bị dừng đột ngột (crash) ngay tại thời điểm đó.

# 2. Nếu xóa ShowMaker, đến lượt Chovy chương trình sẽ báo lỗi gì? Vì sao?
# Màn hình Console sẽ in ra thông báo lỗi ValueError: invalid literal for int() with base 10: 'ba'.
# Vì sao: Tuyển thủ "Chovy" có dữ liệu số mạng chết được API trả về là chuỗi "ba". Khi hàm int(d) được 
# gọi, Python không thể chuyển đổi một chuỗi ký tự chữ thành một số nguyên cơ số 10, dẫn đến việc ném 
# ra ngoại lệ ValueError.

# 3. Đánh giá cách đặt tên biến và đề xuất Clean Code
# Đánh giá: Cách đặt tên biến hiện tại (ds, x, n, k, d, a) vi phạm nghiêm trọng nguyên 
# tắc Clean Code. Đây là kiểu đặt tên viết tắt, đơn ký tự, ép người đọc phải 
# tự "dịch" mã và suy đoán ý nghĩa, dễ dẫn đến nhầm lẫn trong các dự án lớn.
# Đề xuất thay đổi:
# ds -> player_data_list hoặc tournament_stats
# x -> player_record hoặc player_stat
# n -> player_name hoặc name
# k -> kills
# d -> deaths
# a -> assists

# 4. Lợi ích của việc tách hàm calculate_kda theo nguyên tắc DRY
# Tái sử dụng : Bạn có thể dùng hàm này ở bất kỳ đâu trong hệ 
# thống (hiển thị trên livestream, làm bảng thống kê tổng kết mùa giải, hoặc tính toán MVP) 
# mà không cần viết lại công thức.Dễ bảo trì: Nếu ban tổ chức giải đấu 
# thay đổi công thức tính KDA , bạn chỉ cần sửa đúng 1 nơi duy nhất trong 
# hàm calculate_kda thay vì đi tìm và sửa ở tất cả các file.
# Dễ kiểm thử: Giúp kỹ sư QA dễ dàng viết các bản kiểm thử tự động (Unit Test) cho 
# riêng logic tính toán này với các tham số đầu vào khác nhau.

tournament_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5"),
    ("Knight", "8", "1", "12")
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    if deaths == 0:
        raise ZeroDivisionError()
    return (kills + assists) / deaths

def process_tournament_kda(player_data_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_data_list:
        name, kills_str, deaths_str, assists_str = player_record
        
        try:
            kills = int(kills_str)
            deaths = int(deaths_str)
            assists = int(assists_str)
            
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"[{name}]: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            print(f"[{name}]: Lỗi dữ liệu không hợp lệ!")
            continue

process_tournament_kda(tournament_stats)