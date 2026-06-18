# 1. Phân tích lỗi (Code Review)
# Tính Đa Hình (Polymorphism) trong vòng lặp:
# Vòng lặp for hero in team_heroes: hero.use_ultimate() thể hiện tính đa hình vì nó không cần biết đối tượng hero cụ thể là Mage hay Assassin. Nó chỉ cần biết rằng mọi đối tượng nằm trong danh sách đều có "hợp đồng" chung là phương thức use_ultimate(). Tại thời điểm thực thi (runtime), Python tự động xác định đối tượng là kiểu gì và gọi đúng phiên bản hàm của kiểu đó.

# Hậu quả của việc báo lỗi muộn:
# Với đoạn code cũ, Assassin vẫn được khởi tạo bình thường vì Python không thực hiện kiểm tra ràng buộc tại thời điểm biên dịch (compile-time). Lỗi chỉ "phát nổ" khi code thực thi đến dòng lệnh hero.use_ultimate(). Trong thực tế, điều này là thảm họa vì lỗi xảy ra ngay giữa lúc người chơi đang trải nghiệm (giao tranh), gây treo game hoặc crash, làm giảm uy tín của sản phẩm và khiến việc debug trở nên khó khăn hơn do lỗi nằm cách xa vị trí khởi tạo thực tế.

# Khi sử dụng abc và @abstractmethod:
# Khi bạn áp dụng ABC, hệ thống sẽ thực hiện kiểm tra ràng buộc ngay tại thời điểm bạn cố gắng khởi tạo lớp Assassin (lúc tạo đối tượng). Nếu Assassin chưa ghi đè use_ultimate(), Python sẽ ngay lập tức báo lỗi (TypeError: Can't instantiate abstract class Assassin...). Nó không cho phép bạn tạo ra một đối tượng "bị lỗi" ngay từ đầu.

# Nguyên lý Fail Fast:
# Nguyên lý này được thể hiện qua việc đẩy thời điểm phát hiện lỗi từ Runtime (lúc đang đánh nhau) lên Instantiation time (lúc vừa mới khởi tạo đối tượng). Bằng cách ép buộc lớp cha phải được kế thừa đầy đủ, chúng ta đảm bảo rằng chỉ những đối tượng "khỏe mạnh" và đầy đủ chức năng mới được phép tồn tại trong môi trường game.

from abc import ABC, abstractmethod


class Hero(ABC):
    @abstractmethod
    def use_ultimate(self):
        pass


class Mage(Hero):
    def use_ultimate(self):
        print(" Pháp Sư tung chiêu: MƯA SAO BĂNG!")


class Assassin(Hero):
    
    def use_ultimate(self):
        print(" Sát Thủ tung chiêu: ÁM SÁT TỪ PHÍA SAU!")


print("--- LOADING TRẬN ĐẤU ---")

team_heroes = [Mage(), Assassin()] 
print("Tải trận đấu thành công! Các tướng đã sẵn sàng...")

print("\n--- GIAO TRANH TỔNG BẮT ĐẦU ---")
for hero in team_heroes:
    hero.use_ultimate()