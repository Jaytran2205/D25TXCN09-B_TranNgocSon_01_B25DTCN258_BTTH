import json
import os
import sys
from datetime import datetime

# Configure UTF-8 encoding for Windows terminal
sys.stdout.reconfigure(encoding='utf-8')

class PlayerManager:
    def __init__(self, data_file='data.json'):
        self.data_file = data_file
        self.players = []
        self.load_data()
    
    def load_data(self):
        """Load data from JSON file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.players = json.load(f)
                print(f"[OK] Đã tải {len(self.players)} cầu thủ từ file.")
            else:
                self.players = []
                print("[WARNING] File data.json không tồn tại. Tạo danh sách mới.")
        except Exception as e:
            print(f"[ERROR] Lỗi khi tải dữ liệu: {e}")
            self.players = []
    
    def save_data(self):
        """Save data to JSON file"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.players, f, ensure_ascii=False, indent=2)
            print("[OK] Dữ liệu đã được lưu.")
        except Exception as e:
            print(f"[ERROR] Lỗi khi lưu dữ liệu: {e}")
    
    def calculate_achievement(self, ban_thang, kien_tao):
        """Calculate score and classification"""
        diem_thanh_tich = (ban_thang * 2) + kien_tao
        
        if diem_thanh_tich > 40:
            danh_hieu = "Vàng"
        elif diem_thanh_tich > 20:
            danh_hieu = "Bạc"
        else:
            danh_hieu = "Đồng"
        
        return diem_thanh_tich, danh_hieu
    
    def is_valid_number(self, value):
        """Validate number >= 0"""
        try:
            num = float(value)
            return num >= 0
        except ValueError:
            return False
    
    def find_player_by_id(self, player_id):
        """Find player by ID"""
        for i, player in enumerate(self.players):
            if player['ma_ct'].lower() == player_id.lower():
                return i
        return -1
    
    # Chức năng 1: Hiển thị danh sách cầu thủ
    def display_players(self):
        """Display all players"""
        if not self.players:
            print("[ERROR] Danh sách cầu thủ trống!")
            return
        
        print("\n" + "="*120)
        print(f"{'Mã CT':<10} {'Tên':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Điểm TT':<10} {'Danh hiệu':<12}")
        print("="*120)
        
        for player in self.players:
            print(f"{player['ma_ct']:<10} {player['ten_ct']:<25} {player['so_tran']:<10} "
                  f"{player['ban_thang']:<12} {player['kien_tao']:<10} {player['diem_thanh_tich']:<10} {player['danh_hieu']:<12}")
        
        print("="*120)
        print(f"Tổng cộng: {len(self.players)} cầu thủ\n")
    
    # Chức năng 2: Thêm mới cầu thủ
    def add_player(self):
        """Add a new player"""
        print("\n--- THÊM MỚI CẦU THỦ ---")
        
        # Input Mã CT
        while True:
            player_id = input("Nhập Mã CT: ").strip()
            if not player_id:
                print("[ERROR] Mã CT không được để trống!")
                continue
            
            if self.find_player_by_id(player_id) != -1:
                print("[ERROR] Mã CT đã tồn tại! Vui lòng nhập mã khác.")
                continue
            break
        
        # Input Tên
        ten = input("Nhập Tên cầu thủ: ").strip()
        if not ten:
            print("[ERROR] Tên không được để trống!")
            return
        
        # Input Số trận
        while True:
            try:
                so_tran = int(input("Nhập Số trận: "))
                if not self.is_valid_number(so_tran):
                    print("[ERROR] Số trận phải >= 0!")
                    continue
                break
            except ValueError:
                print("[ERROR] Vui lòng nhập số hợp lệ!")
        
        # Input Bàn thắng
        while True:
            try:
                ban_thang = int(input("Nhập Bàn thắng: "))
                if not self.is_valid_number(ban_thang):
                    print("[ERROR] Bàn thắng phải >= 0!")
                    continue
                break
            except ValueError:
                print("[ERROR] Vui lòng nhập số hợp lệ!")
        
        # Input Kiến tạo
        while True:
            try:
                kien_tao = int(input("Nhập Kiến tạo: "))
                if not self.is_valid_number(kien_tao):
                    print("[ERROR] Kiến tạo phải >= 0!")
                    continue
                break
            except ValueError:
                print("[ERROR] Vui lòng nhập số hợp lệ!")
        
        # Calculate achievement
        diem_thanh_tich, danh_hieu = self.calculate_achievement(ban_thang, kien_tao)
        
        # Create new player
        new_player = {
            'ma_ct': player_id,
            'ten_ct': ten,
            'so_tran': so_tran,
            'ban_thang': ban_thang,
            'kien_tao': kien_tao,
            'diem_thanh_tich': diem_thanh_tich,
            'danh_hieu': danh_hieu
        }
        
        self.players.append(new_player)
        self.save_data()
        print(f"[OK] Đã thêm cầu thủ {player_id} thành công!")
    
    # Chức năng 3: Cập nhật thông tin cầu thủ
    def update_player(self):
        """Update player information"""
        print("\n--- CẬP NHẬT THÔNG TIN CẦU THỦ ---")
        
        player_id = input("Nhập Mã CT cần cập nhật: ").strip()
        idx = self.find_player_by_id(player_id)
        
        if idx == -1:
            print("[ERROR] Cầu thủ không tồn tại!")
            return
        
        player = self.players[idx]
        print(f"[OK] Tìm thấy: {player['ten_ct']}")
        
        # Update Bàn thắng
        while True:
            try:
                ban_thang_str = input(f"Nhập Bàn thắng mới (Enter để giữ nguyên {player['ban_thang']}): ").strip()
                if not ban_thang_str:
                    break
                ban_thang = int(ban_thang_str)
                if not self.is_valid_number(ban_thang):
                    print("[ERROR] Bàn thắng phải >= 0!")
                    continue
                player['ban_thang'] = ban_thang
                break
            except ValueError:
                print("[ERROR] Vui lòng nhập số hợp lệ!")
        
        # Update Kiến tạo
        while True:
            try:
                kien_tao_str = input(f"Nhập Kiến tạo mới (Enter để giữ nguyên {player['kien_tao']}): ").strip()
                if not kien_tao_str:
                    break
                kien_tao = int(kien_tao_str)
                if not self.is_valid_number(kien_tao):
                    print("[ERROR] Kiến tạo phải >= 0!")
                    continue
                player['kien_tao'] = kien_tao
                break
            except ValueError:
                print("[ERROR] Vui lòng nhập số hợp lệ!")
        
        # Recalculate achievement
        diem_thanh_tich, danh_hieu = self.calculate_achievement(player['ban_thang'], player['kien_tao'])
        player['diem_thanh_tich'] = diem_thanh_tich
        player['danh_hieu'] = danh_hieu
        
        self.save_data()
        print(f"[OK] Cập nhật cầu thủ {player_id} thành công!")
    
    # Chức năng 4: Xóa cầu thủ
    def delete_player(self):
        """Delete a player"""
        print("\n--- XÓA CẦU THỦ ---")
        
        player_id = input("Nhập Mã CT cần xóa: ").strip()
        idx = self.find_player_by_id(player_id)
        
        if idx == -1:
            print("[ERROR] Cầu thủ không tồn tại!")
            return
        
        player = self.players[idx]
        print(f"Cầu thủ: {player['ten_ct']} (Mã: {player['ma_ct']})")
        
        confirm = input("Bạn có chắc muốn xóa? (y/n): ").strip().lower()
        if confirm == 'y':
            self.players.pop(idx)
            self.save_data()
            print(f"[OK] Đã xóa cầu thủ {player_id} thành công!")
        else:
            print("[WARNING] Hủy xóa.")
    
    # Chức năng 5: Tìm kiếm cầu thủ
    def search_player(self):
        """Search player by ID or name"""
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        print("1. Tìm theo Mã CT")
        print("2. Tìm theo Tên (gần đúng)")
        
        choice = input("Chọn cách tìm (1-2): ").strip()
        
        if choice == '1':
            player_id = input("Nhập Mã CT: ").strip()
            idx = self.find_player_by_id(player_id)
            if idx != -1:
                player = self.players[idx]
                print("\n" + "="*120)
                print(f"{'Mã CT':<10} {'Tên':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Điểm TT':<10} {'Danh hiệu':<12}")
                print("="*120)
                print(f"{player['ma_ct']:<10} {player['ten_ct']:<25} {player['so_tran']:<10} "
                      f"{player['ban_thang']:<12} {player['kien_tao']:<10} {player['diem_thanh_tich']:<10} {player['danh_hieu']:<12}")
                print("="*120 + "\n")
            else:
                print("[ERROR] Không tìm thấy cầu thủ!")
        
        elif choice == '2':
            name = input("Nhập Tên (hoặc một phần): ").strip().lower()
            results = [p for p in self.players if name in p['ten_ct'].lower()]
            
            if results:
                print("\n" + "="*120)
                print(f"{'Mã CT':<10} {'Tên':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Điểm TT':<10} {'Danh hiệu':<12}")
                print("="*120)
                for player in results:
                    print(f"{player['ma_ct']:<10} {player['ten_ct']:<25} {player['so_tran']:<10} "
                          f"{player['ban_thang']:<12} {player['kien_tao']:<10} {player['diem_thanh_tich']:<10} {player['danh_hieu']:<12}")
                print("="*120 + "\n")
            else:
                print("[ERROR] Không tìm thấy cầu thủ!")
    
    # Chức năng 6: Sắp xếp danh sách
    def sort_players(self):
        """Sort players"""
        print("\n--- SẮP XẾP DANH SÁCH CẦU THỦ ---")
        print("1. Sắp xếp theo Điểm thành tích (giảm dần)")
        print("2. Sắp xếp theo Bàn thắng (giảm dần)")
        
        choice = input("Chọn cách sắp xếp (1-2): ").strip()
        
        if choice == '1':
            self.players.sort(key=lambda x: x['diem_thanh_tich'], reverse=True)
            print("[OK] Đã sắp xếp theo Điểm thành tích (giảm dần)!")
        elif choice == '2':
            self.players.sort(key=lambda x: x['ban_thang'], reverse=True)
            print("[OK] Đã sắp xếp theo Bàn thắng (giảm dần)!")
        else:
            print("[ERROR] Lựa chọn không hợp lệ!")
            return
        
        self.save_data()
        self.display_players()
    
    # Chức năng 7: Thống kê theo danh hiệu
    def statistics_achievement(self):
        """Statistics by achievement"""
        print("\n--- THỐNG KÊ CẦU THỦ THEO DANH HIỆU ---")
        
        if not self.players:
            print("[ERROR] Danh sách cầu thủ trống!")
            return
        
        # Separate by achievement
        vang = [p for p in self.players if p['danh_hieu'] == 'Vàng']
        bac = [p for p in self.players if p['danh_hieu'] == 'Bạc']
        dong = [p for p in self.players if p['danh_hieu'] == 'Đồng']
        
        # Display each group
        for loai, players_list in [('Vàng', vang), ('Bạc', bac), ('Đồng', dong)]:
            print(f"\n{'='*120}")
            print(f"DANH HIỆU: {loai.upper()} ({len(players_list)} cầu thủ)")
            print("="*120)
            print(f"{'Mã CT':<10} {'Tên':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Điểm TT':<10} {'Danh hiệu':<12}")
            print("="*120)
            
            if players_list:
                for player in players_list:
                    print(f"{player['ma_ct']:<10} {player['ten_ct']:<25} {player['so_tran']:<10} "
                          f"{player['ban_thang']:<12} {player['kien_tao']:<10} {player['diem_thanh_tich']:<10} {player['danh_hieu']:<12}")
            else:
                print("(Không có cầu thủ)")
        
        print("="*120 + "\n")
    
    # Chức năng 8: Thống kê số lượng
    def count_achievement(self):
        """Count players by achievement"""
        print("\n--- THỐNG KÊ SỐ LƯỢNG CẦU THỦ THEO DANH HIỆU ---")
        
        if not self.players:
            print("[ERROR] Danh sách cầu thủ trống!")
            return
        
        vang_count = len([p for p in self.players if p['danh_hieu'] == 'Vàng'])
        bac_count = len([p for p in self.players if p['danh_hieu'] == 'Bạc'])
        dong_count = len([p for p in self.players if p['danh_hieu'] == 'Đồng'])
        
        print("\nThống kê số lượng:")
        print("="*40)
        print(f"Danh hiệu Vàng: {vang_count} cầu thủ")
        print(f"Danh hiệu Bạc : {bac_count} cầu thủ")
        print(f"Danh hiệu Đồng: {dong_count} cầu thủ")
        print("="*40)
        print(f"Tổng cộng: {len(self.players)} cầu thủ\n")
    
    # Chức năng 9: Hiển thị cầu thủ có nhiều/ít danh hiệu
    def find_extreme_players(self):
        """Find players with highest and lowest achievements"""
        print("\n--- CẦU THỦ CÓ NHIỀU VÀ ÍT DANH HIỆU NHẤT ---")
        
        if not self.players:
            print("[ERROR] Danh sách cầu thủ trống!")
            return
        
        # Count achievements
        achievement_count = {}
        for player in self.players:
            ma_ct = player['ma_ct']
            danh_hieu = player['danh_hieu']
            if ma_ct not in achievement_count:
                achievement_count[ma_ct] = {'player': player, 'count': 0}
            achievement_count[ma_ct]['count'] += 1
        
        # Find max and min
        max_player = max(achievement_count.values(), key=lambda x: x['count'])
        min_player = min(achievement_count.values(), key=lambda x: x['count'])
        
        print("\n[HIGHEST] CẦU THỦ CÓ NHIỀU DANH HIỆU NHẤT:")
        print("="*120)
        print(f"{'Mã CT':<10} {'Tên':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Điểm TT':<10} {'Danh hiệu':<12}")
        print("="*120)
        p = max_player['player']
        print(f"{p['ma_ct']:<10} {p['ten_ct']:<25} {p['so_tran']:<10} "
              f"{p['ban_thang']:<12} {p['kien_tao']:<10} {p['diem_thanh_tich']:<10} {p['danh_hieu']:<12}")
        print("="*120)
        
        print("\n[LOWEST] CẦU THỦ CÓ ÍT DANH HIỆU NHẤT:")
        print("="*120)
        print(f"{'Mã CT':<10} {'Tên':<25} {'Số trận':<10} {'Bàn thắng':<12} {'Kiến tạo':<10} {'Điểm TT':<10} {'Danh hiệu':<12}")
        print("="*120)
        p = min_player['player']
        print(f"{p['ma_ct']:<10} {p['ten_ct']:<25} {p['so_tran']:<10} "
              f"{p['ban_thang']:<12} {p['kien_tao']:<10} {p['diem_thanh_tich']:<10} {p['danh_hieu']:<12}")
        print("="*120 + "\n")

def display_menu():
    """Display main menu"""
    print("\n" + "="*50)
    print("  CHƯƠNG TRÌNH QUẢN LÝ CẦU THỦ BÓ ĐÁ".center(50))
    print("="*50)
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ có nhiều và ít danh hiệu nhất")
    print("0. Thoát")
    print("="*50)

def main():
    """Main function"""
    manager = PlayerManager()
    
    while True:
        display_menu()
        choice = input("Chọn chức năng (0-9): ").strip()
        
        if choice == '1':
            manager.display_players()
        elif choice == '2':
            manager.add_player()
        elif choice == '3':
            manager.update_player()
        elif choice == '4':
            manager.delete_player()
        elif choice == '5':
            manager.search_player()
        elif choice == '6':
            manager.sort_players()
        elif choice == '7':
            manager.statistics_achievement()
        elif choice == '8':
            manager.count_achievement()
        elif choice == '9':
            manager.find_extreme_players()
        elif choice == '0':
            print("\n[GOODBYE] Cảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("[ERROR] Lựa chọn không hợp lệ! Vui lòng chọn lại.")

if __name__ == "__main__":
    main()
