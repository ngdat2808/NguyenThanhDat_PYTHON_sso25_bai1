class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        clean_name = new_name.strip()
        if not clean_name:
            raise ValueError("Tên tài khoản không được để trống!")
        self._account_name = clean_name.upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            raise ValueError("Phí giao dịch không được âm!")
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải > 0!")
            return False
        self.__balance += amount
        print(f"Nap tiền thành công: +{amount:,} VND")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Lỗi: SỐ tiền giao dịch phải > 0!")
            return False

        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Lỗi: Số tiền không đủ để thực hiện giao dịch!")
            return False

        self.__balance -= total_deduction
        print(f"Rút thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        return True

    def display_info(self):
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def main():
    account_list = []
    while True:
        choice = input("""
    ===== VIETCOMBANK DIGIBANK SIMULATOR =====
    1. Mở tài khoản mới
    2. Xem thông tin tài khoản
    3. Giao dịch Nạp / Rút tiền
    4. Cập nhật Tên chủ tài khoản
    5. Đổi phí giao dịch hệ thống
    6. Thoát chương trình
    ==========================================
    Chọn chức năng (1-6): """)
        match choice:
            case "1":
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                while True:
                    account = input("Nhập số tài khoản 10 chữ số: ").strip()
                    if BankAccount.validate_account_number(account):
                        is_dup = False
                        for acc in account_list:
                            if acc.account_number == account:
                                is_dup = True
                                break
                        if is_dup:
                            print("Lỗi: Số tài khoản này đã tồn tại trên hệ thống!")
                            continue
                        break
                    print("Số tài khoản không hợp lệ! Tài khoản phải đúng 10 chữ số")

                name_account = input("Nhập tên chủ tài khoản: ")
                try:
                    cur_account = BankAccount(account, name_account)
                    account_list.append(cur_account)
                    print("\nMở tài khoản thành công!")
                    print(f"Số tài khoản: {cur_account.account_number}")
                    print(f"Tên chủ tài khoản: {cur_account.account_name}")
                except ValueError:
                    print("Lỗi")

            case "2":
                print("--- THÔNG TIN TÀI KHOẢN ---")
                if not account_list:
                    print("Hệ thống chưa có thông tin tài khoản nào!")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    find_num = input("Nhập số tài khoản cần xem: ").strip()

                    found_account = None
                    for acc in account_list:
                        if acc.account_number == find_num:
                            found_account = acc
                            break
                        
                    if found_account is not None:
                        found_account.display_info()
                    else:
                        print("Không tìm thấy tài khoản có số vừa nhập!")
                    
            case '3':
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                if not account_list:
                    print("Hệ thống chưa có tài khoản nào! Vui lòng mở tài khoản ở Chức năng 1.")
                else:
                    search_num = input("Nhập số tài khoản cần giao dịch: ").strip()
                    
                    # QUAY LẠI CÁCH CŨ: Dùng duy nhất 1 biến kết hợp
                    found_account = None
                    for acc in account_list:
                        if acc.account_number == search_num:
                            found_account = acc
                            break
                    
                    if found_account is None:
                        print("Không tìm thấy số tài khoản này!")
                    else:
                        print("1. Nạp tiền")
                        print("2. Rút tiền")
                        action = input("Chọn loại giao dịch (1-2): ").strip()
                        try:
                            amount = int(input("Nhập số tiền giao dịch: "))
                            if action == "1":
                                found_account.deposit(amount)
                            elif action == "2":
                                found_account.withdraw(amount)
                            else:
                                print("Lựa chọn loại giao dịch không hợp lệ!")
                            print(f"Số dư mới: {found_account.balance:,} VND")
                        except ValueError:
                            print("Lỗi: Số tiền giao dịch phải là số nguyên!")
            case '4':
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                if not account_list:
                    print("Hệ thống chưa có tài khoản nào! Vui lòng mở tài khoản ở Chức năng 1.")
                else:
                    search_num = input("Nhập số tài khoản cần đổi tên: ").strip()
                    
                    # QUAY LẠI CÁCH CŨ: Dùng duy nhất 1 biến kết hợp
                    found_account = None
                    for acc in account_list:
                        if acc.account_number == search_num:
                            found_account = acc
                            break
                    
                    if found_account is None:
                        print("Không tìm thấy số tài khoản này!")
                    else:
                        new_name = input("Nhập tên mới: ")
                        try:
                            found_account.account_name = new_name
                            print(f"Cập nhật thành công. Tên mới: {found_account.account_name}")
                        except ValueError as e:
                            print(e)
            case '5':
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: "))
                    BankAccount.update_transaction_fee(new_fee)
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")
                except ValueError as e:
                    if "invalid literal" in str(e):
                        print("Lỗi: Phí giao dịch phải là một số nguyên!")
                    else:
                        print(e)
                    print(f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND")

            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập (1-6): ")


if __name__ == "__main__":
    main()
