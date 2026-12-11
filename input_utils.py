"""터미널 입력을 읽고 선택 범위를 확인하는 공통 함수.

입력 중단 신호는 호출자에게 전달해 게임이 저장과 종료를 처리하도록 한다."""


def read_text(prompt):
    """비어 있지 않은 문자열을 입력받아 앞뒤 공백을 제거해 반환한다."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("⚠️ 입력이 비어 있습니다. 내용을 입력하세요.")


def read_yes_no(prompt):
    """y 또는 n을 입력받아 y면 True, n이면 False를 반환한다."""
    while True:
        answer = input(prompt).strip().lower()
        # 한글 자판 상태에서 y/n 키를 누르면 'ㅛ'/'ㅜ'가 입력되므로 함께 허용한다.
        if answer in ("y", "yes", "ㅛ"):
            return True
        if answer in ("n", "no", "ㅜ"):
            return False
        print("⚠️ y 또는 n으로 입력하세요.")


def parse_int(raw, min_value, max_value):
    """문자열을 min_value 이상 max_value 이하의 정수로 바꾼다.

    - 입력 앞뒤 공백은 제거한다. (" 1 " -> 1)
    반환값: 성공하면 (정수, None), 실패하면 (None, 안내 메시지)
    """
    guide = f"{min_value}-{max_value} 사이의 숫자를 입력하세요."
    text = raw.strip()
    if text == "":
        return None, f"⚠️ 입력이 비어 있습니다. {guide}"
    try:
        number = int(text)
    except ValueError:
        return None, f"⚠️ 잘못된 입력입니다. {guide}"
    if not min_value <= number <= max_value:
        return None, f"⚠️ 잘못된 입력입니다. {guide}"
    return number, None


def read_int(prompt, min_value, max_value):
    """min_value 이상 max_value 이하의 정수를 입력받을 때까지 반복해서 묻는다.

    빈 입력, 숫자가 아닌 입력, 범위 밖 숫자는 안내 메시지를 보여 주고 다시 묻는다.
    """
    while True:
        number, error = parse_int(input(prompt), min_value, max_value)
        if error is None:
            return number
        print(error)
