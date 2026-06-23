class Salesperson: 
    def __init__(self, s_id, name, base_salary, sales_amount, commission_rate):
        self.s_id = s_id
        self.name = name
        self.base_salary = base_salary
        self.sales_amount = sales_amount
        self.commission_rate = commission_rate
        self.commission_amount = 0
        self.total_income = 0
        self.income_type = ''

        self.calculate_commission()
        self.calculate_income()
        self.classify_income()

    def calculate_commission(self):
        self.commission_amount = (self.sales_amount * self.commission_rate) / 100

    def calculate_income(self):
        # Thu nhập = Lương cứng + Tiền hoa hồng
        self.total_income = self.base_salary + self.commission_amount

    def classify_income(self):
        if self.total_income < 8000000:
            self.income_type = 'Thấp'
        elif self.total_income < 15000000:
            self.income_type = 'Trung bình'
        elif self.total_income < 30000000:
            self.income_type = 'Khá'
        else:
            self.income_type = 'Xuất Sắc'


class SalespersonManager:
    def __init__(self):
        self.salespersons = []

    def _find_by_id(self, s_id):
        for s in self.salespersons:
            if s.s_id.lower() == s_id.lower():
                return s
        return None

    def add_salesperson(self):
        print("\n----- THÊM MỚI NHÂN VIÊN -----")
        while True:
            s_id = input("Nhập mã nhân viên: ").strip()
            if self._find_by_id(s_id):
                print("Mã nhân viên đã tồn tại! Vui lòng nhập mã khác.")
            else:
                break
        
        name = input("Nhập họ tên nhân viên: ").strip()
        try:
            base_salary = float(input("Nhập lương cứng: "))
            sales_amount = float(input("Nhập doanh số bán hàng: "))
            commission_rate = float(input("Nhập tỷ lệ hoa hồng (%): "))
            
            
            new_sp = Salesperson(s_id, name, base_salary, sales_amount, commission_rate)
            self.salespersons.append(new_sp)
            print(f"Thêm nhân viên '{name}' thành công!")
        except ValueError:
            print("Lỗi! Lương, doanh số và tỷ lệ phải là số.")

    def show_all(self):
        print('\n----- DANH SÁCH NHÂN VIÊN BÁN HÀNG -----')
        if not self.salespersons:
            print("Danh sách nhân viên bán hàng đang rỗng!")
            return
       
        header = f"{'Mã NV':<7} | {'Họ tên nhân viên':<20} | {'Lương cứng':<12} | {'Doanh số':<12} | {'Tỷ lệ hoa hồng':<14} | {'Tổng thu nhập':<14} | {'Phân loại':<10}"
        print(header)
        print('-' * len(header))
        
        for s in self.salespersons:
            print(f"{s.s_id:<7} | {s.name:<20} | {s.base_salary:<12,.0f} | {s.sales_amount:<12,.0f} | {s.commission_rate:<12.1f}% | {s.total_income:<14,.0f} | {s.income_type:<10}")

    def update_salesperson(self):
        print("\n----- CẬP NHẬT NHÂN VIÊN -----")
        find_id = input("Nhập mã nhân viên cần cập nhật: ").strip()
        s = self._find_by_id(find_id)
        
        if s:
            print(f"Đang cập nhật cho nhân viên: {s.name}")
            try:
                s.base_salary = float(input(f"Nhập lương cứng mới (Hiện tại: {s.base_salary}): "))
                s.sales_amount = float(input(f"Nhập doanh số mới (Hiện tại: {s.sales_amount}): "))
                s.commission_rate = float(input(f"Nhập tỷ lệ hoa hồng mới (Hiện tại: {s.commission_rate}%): "))
                
             
                s.calculate_commission()
                s.calculate_income()
                s.classify_income()
                print("Cập nhật thông tin thành công!")
            except ValueError:
                print("Lỗi! Dữ liệu nhập vào phải là số.")
        else:
            print("Không tìm thấy mã nhân viên cần cập nhật!")

    def delete_salesperson(self):
        print("\n----- XÓA NHÂN VIÊN -----")
        s_id = input("Nhập mã nhân viên muốn xóa: ").strip()  
        s = self._find_by_id(s_id)
        if s:
            self.salespersons.remove(s)
            print(f"Đã xóa nhân viên '{s.name}' thành công!")
        else:
            print("Không tìm thấy mã nhân viên cần xóa!")

    def search_salesperson(self):
        print("\n----- TÌM KIẾM NHÂN VIÊN -----")
        search_name = input('Nhập vào tên nhân viên bạn muốn tìm: ').strip().lower()
        results = [s for s in self.salespersons if search_name in s.name.lower()]
        
        if not results:
            print("Không tìm thấy nhân viên nào có tên phù hợp.")
            return
            
        header = f"{'Mã NV':<7} | {'Họ tên nhân viên':<20} | {'Tổng thu nhập':<14} | {'Phân loại':<10}"
        print(header)
        print('-' * len(header))
        for s in results:
            print(f"{s.s_id:<7} | {s.name:<20} | {s.total_income:<14,.0f} | {s.income_type:<10}")


def main():
    manager = SalespersonManager()  
    while True:
        choice = input(''' 
        ================ MENU ================
        1. Hiển thị danh sách nhân viên bán hàng
        2. Thêm nhân viên bán hàng mới
        3. Cập nhật nhân viên bán hàng
        4. Xóa nhân viên bán hàng
        5. Tìm kiếm nhân viên bán hàng
        6. Thoát
        =====================================
        Nhập lựa chọn của bạn: ''').strip()
        
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_salesperson()
            case '3':
                manager.update_salesperson()
            case '4':
                manager.delete_salesperson()
            case '5':
                manager.search_salesperson()
            case '6':
                print('Cảm ơn bạn đã sử dụng hệ thống quản lý nhân viên bán hàng!')
                break
            case _:
                print("Lỗi! Lựa chọn của bạn không hợp lệ, vui lòng nhập từ 1-6.")

if __name__ == "__main__":
    main()