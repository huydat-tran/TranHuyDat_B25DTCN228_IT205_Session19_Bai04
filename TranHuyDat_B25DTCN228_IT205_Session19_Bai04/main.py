# 1. Tái cấu trúc (PEP 8 & Clean Code)
# - Đơn nhiệm (SRP): Tách riêng hàm calculate_actual_pay để tính lương thực nhận, dễ làm unit test.
# - Đặt tên: Xóa sạch biến rác (ds, p, l), đổi sang snake_case chuẩn chỉ (roster_list, player_id).
# - Bẫy lỗi: Ép qua hàm float_input kết hợp try-except chặn người dùng gõ chữ gây sập app.
# 2. Ghi nhật ký (Logging)
# - File lưu: tournament_app.log (Nằm cùng folder bằng Path(__file__).parent).
# - Format: [%(asctime)s] - [%(levelname)s] - %(message)s
# - Các mức log: INFO (thao tác chuẩn), WARNING (nhập trùng ID, sai tiền), ERROR (mất key data).
# 3. Thiết kế hàm update_player(roster_list)
# - Input: roster_list (mảng các dict tuyển thủ).
# - Output: None (Sửa trực tiếp trên RAM rồi in ra màn hình).
# - Exceptions: Nhập sai ID (find_player_index trả về -1 -> hiện lỗi, ghi log), nhập sai tiền (vòng lặp bắt nhập lại).
# - Mã giả (Pseudocode):
# - Nhập player_id -> .strip().upper() để lọc mã rác.
# - index = find_player_index(player_id)
# - Nếu index == -1: Hiện lỗi -> Ghi log WARNING -> Thoát hàm.
# -  Ngược lại:
# -  Lấy tuyển thủ p = roster_list[index].
# -  Chọn 1 (Sửa lương): new_salary = float_input("lương") -> Ghi log INFO -> Gán p["salary"] = new_salary.
# -  Chọn 2 (Sửa trạng thái): Nhập 1 (Active) hoặc 2 (Benched) -> Ghi log INFO -> Cập nhật p["status"].

from pathlib import Path
import logging

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active",
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active",
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched",
    },
]


file_log_path = Path(__file__).parent / "tournament_app.log"

logging.basicConfig(
    filename=file_log_path,
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8",
)


def calculate_actual_pay(p: dict):
    return p["salary"] * 0.5 if p.get("status") == "Benched" else p["salary"]


def find_player_index(player_id: str):
    return next(
        (i for i, player in enumerate(roster) if player_id == player["player_id"]), -1
    )


def float_input(subject_name: str):
    while True:
        try:
            salary = float(input(f"Nhập {subject_name} của tuyển thủ: "))

            if salary <= 0:
                print(f"{subject_name.capitalize()} tuyển thủ phải là số dương")
                continue
            return salary
        except ValueError:
            print(f"{subject_name} tuyển thủ phải là số nguyên dương")
            logging.warning(f"Failed to sign player - Invalid {subject_name} input")


def display_roster(roster_list: list):
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster_list:
        print("Đội hình hiện đang trống")
        return

    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<10} | Trạng thái"
    )
    print("-" * 75)
    for p in roster_list:
        status = p.get("status", "Unknown")
        name = f"{p['name']} [DỰ BỊ]" if status == "Benched" else p["name"]
        print(
            f"{p['player_id']:<8} | {name:<20} | {p['role']:<15} | {p['salary']:<10,.1f} | {status}"
        )
    logging.info("Coach viewed the team roster.")


def sign_player(roster_list: list):
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    if find_player_index(player_id) != -1:
        print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại")

        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")

        return

    name = input("NHập tên của tuyển thủ: ").strip().title()
    role = input("Nhập vai trò của tuyển thủ: ").strip().title()

    salary = float_input("lương")

    roster_list.append(
        {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active",
        }
    )
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")


def update_player(roster_list: list):
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()

    index = find_player_index(player_id)

    if index == -1:
        print("Lỗi không tìm thấy tuyển thủ")
        logging.warning(f"Failed to update player - Can't find player {player_id}")
        return

    p = roster_list[index]

    choice = input("""\nBạn muốn cập nhật:
1. Cập nhật lương
2. Cập nhật trạng thái thi đấu
Chọn chức năng cập nhật (1-2): """)

    if choice == "1":
        new_salary = float_input("lương mới")

        logging.info(
            f"Updated player {player_id} salary from {p['salary']} to {new_salary}"
        )
        p["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
    elif choice == "2":
        old_status = p.get("status", "Unknown")
        new_status = input("""\nChọn trạng thái mới:
1. Active
2. Benched
Nhập lựa chọn trạng thái (1-2): """)
        p["status"] = "Active" if new_status == "1" else "Benched"
        logging.info(
            f"Updated player {player_id} status from {old_status} to {p['status']}"
        )
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")


def generate_payroll_report(roster_list: list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    print(
        f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận"
    )
    print("-" * 75)

    if not roster_list:
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    total = 0

    try:
        for p in roster_list:
            if "salary" not in p or "name" not in p:
                raise KeyError
            actual = calculate_actual_pay(p)
            total += actual
            print(
                f"{p['player_id']:<8} | {p['name']:<15} | {p.get('status', 'Unknown'):<10} | {p['salary']:<12,.1f} | {actual:,.1f}"
            )
            print("-" * 75)
        print(f"Tổng quỹ lương hàng tháng: {total:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total}")
    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.\n")
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {e}")


def main():
    while True:
        choice = input("""\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS ===== 
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
================================================== 
Chọn chức năng (1-5): """).strip()

        match choice:
            case "1":
                display_roster(roster)

            case "2":
                sign_player(roster)

            case "3":
                update_player(roster)

            case "4":
                generate_payroll_report(roster)

            case "5":
                print("Đang thoát hệ thống")
                break

            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()
