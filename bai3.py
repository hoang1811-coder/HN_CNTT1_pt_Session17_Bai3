# code
import itertools

teams_list = []
match_schedule = []


def input_teams():
    """
    Nhập danh sách đội tuyển.

    Returns:
        list
    """
    raw_input = input(
        "Nhập các đội (cách nhau bởi dấu phẩy): "
    )

    teams = [
        team.strip().upper()
        for team in raw_input.split(",")
        if team.strip()
    ]

    unique_teams = []

    for team in teams:
        if team not in unique_teams:
            unique_teams.append(team)

    return unique_teams


def create_schedule():
    """
    Tạo lịch thi đấu vòng tròn một lượt.

    Returns:
        list
    """
    matches = itertools.combinations(
        teams_list,
        2
    )

    return [
        f"{team_a} vs {team_b}"
        for team_a, team_b in matches
    ]


def generate_match_ids():
    """
    Sinh mã trận đấu.

    Returns:
        list
    """
    match_ids = []

    for index, match in enumerate(
        match_schedule,
        start=1
    ):
        team_a, team_b = match.split(" vs ")

        code_a = f"{team_a[:3]:X<3}"
        code_b = f"{team_b[:3]:X<3}"

        match_id = (
            f"M{index:02d}-"
            f"{code_a}-"
            f"{code_b}"
        )

        match_ids.append(
            (
                match,
                match_id
            )
        )

    return match_ids


def display_menu():
    """
    Hiển thị menu.
    """
    print("\n============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Combinations)")
    print("3. Tạo mã trận đấu tự động")
    print("4. Đóng hệ thống")
    print("==============================================")


def main():
    """
    Chương trình chính.
    """
    global teams_list
    global match_schedule

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        ).strip()

        if choice == "1":
            print("\n--- NHẬP DANH SÁCH ---")

            teams_list = input_teams()

            print(
                f"Đã ghi nhận "
                f"{len(teams_list)} đội: "
                f"{teams_list}"
            )

        elif choice == "2":
            print(
                "\n--- LỊCH THI ĐẤU VÒNG BẢNG ---"
            )

            if len(teams_list) < 2:
                print(
                    "Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu."
                )
                continue

            match_schedule = create_schedule()

            for index, match in enumerate(
                match_schedule,
                start=1
            ):
                print(
                    f"{index}. {match}"
                )

            print(
                f"Tổng số trận đấu: "
                f"{len(match_schedule)} trận."
            )

        elif choice == "3":
            print(
                "\n--- MÃ TRẬN ĐẤU (MATCH ID) ---"
            )

            if not match_schedule:
                print(
                    "Vui lòng tạo lịch thi đấu trước khi sinh mã ID."
                )
                continue

            ids = generate_match_ids()

            for index, (
                match,
                match_id
            ) in enumerate(
                ids,
                start=1
            ):
                print(
                    f"Trận {index:<2} "
                    f"({match:<20}) "
                    f"-> ID: {match_id}"
                )

        elif choice == "4":
            print(
                "Hệ thống đã đóng."
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


main()