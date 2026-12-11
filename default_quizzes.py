"""책과 자연을 주제로 한 기본 퀴즈 모음."""

from quiz import Quiz


def get_default_quizzes():
    """호출할 때마다 새 퀴즈 목록을 반환한다."""
    return [
        Quiz(
            question="책 표지의 앞면과 뒷면 사이에 제목이 세로로 적힌 좁은 부분은?",
            choices=["면지", "본문", "책등", "띠지"],
            answer=3,
        ),
        Quiz(
            question="해가 뜨는 쪽을 바라보면 어느 방향을 보고 있을까요?",
            choices=["서쪽", "동쪽", "남쪽", "북쪽"],
            answer=2,
        ),
        Quiz(
            question="바다에 사는 동물 중 새끼에게 젖을 먹이는 것은?",
            choices=["고래", "오징어", "문어", "해마"],
            answer=1,
        ),
        Quiz(
            question="무지개에서 빨강과 노랑 사이에 있는 색은?",
            choices=["보라", "초록", "주황", "파랑"],
            answer=3,
        ),
        Quiz(
            question="종이 한 장을 반으로 두 번 접고 펼치면 같은 넓이의 칸이 몇 개 생길까요?",
            choices=["1개", "2개", "3개", "4개"],
            answer=4,
        ),
        Quiz(
            question="밤하늘에서 스스로 빛을 내는 천체는?",
            choices=["달", "별", "화성", "금성"],
            answer=2,
        ),
        Quiz(
            question="배가 항구에 들어올 때 빛으로 길을 알려 주는 건물은?",
            choices=["풍차", "등대", "온실", "정자"],
            answer=2,
        ),
        Quiz(
            question="다음 중 현을 활로 문질러 소리를 내는 악기는?",
            choices=["바이올린", "플루트", "큰북", "트럼펫"],
            answer=1,
        ),
    ]
