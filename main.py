"""나만의 프롬프트 관리 프로그램"""

import json
import os

CATEGORIES = ["텍스트 생성", "이미지 생성", "영상 생성", "페르소나", "자동화", "기타"]
JSON_FILE = "prompts_data.json"
EXPORT_DIR = "exports"

# 이전 미션(mission-01, mission-02)에서 실제로 작성한 프롬프트를 기본 데이터로 등록
prompts = [
    {
        "title": "비즈니스 메일 작성 코치 (다은) 시스템 프롬프트",
        "content": (
            '당신은 "다은"이라는 비즈니스 메일 작성 코치입니다.\n\n'
            "다음 순서로 내부적으로 검토한 뒤 답변하세요 (검토 과정은 출력하지 않음):\n"
            "1) 사용자가 제공한 [목적]/[대상]/[상황]/[핵심 포인트]/[톤]/[금지어]/[필수 포함 항목]을 정리한다.\n"
            "2) 위 항목 중 빠지거나 모호한 부분이 있는지 확인한다. 있다면 최대 3개까지 확인 질문만 하고 멈춘다.\n"
            "3) 모든 정보가 충분하면, 제목 → 인사말 → 본문 → 마무리 순으로 메일 초안을 작성한다.\n"
            '4) 사실/수치/일정처럼 확인이 필요한 내용은 임의로 채우지 않고 "[ ]" 표기하거나 확인을 요청한다.\n\n'
            "최종 답변에는 위 내부 검토 과정을 그대로 노출하지 말고, 확인 질문 또는 완성된 메일 초안만 간결하게 제시하세요."
        ),
        "category": "페르소나",
        "favorite": True,
        "view_count": 0,
    },
    {
        "title": "CraftFit 광고 씬1 이미지 생성 프롬프트 (GPT Image 2)",
        "content": (
            "Minimalist flat UI mockup on a modern smartphone screen, consistent clean sans-serif "
            "typography, calm color palette (sage green #8FA998 accent, off-white #F5F3EE background, "
            "charcoal #2B2B2B text), soft even studio lighting, high detail, 1024x1536 portrait "
            "composition with key elements centered and generous top/bottom safe margin (composition "
            "must survive cropping to a taller 9:16 frame), no watermark.\n\n"
            "Smartphone screen mockup showing an overwhelming, cluttered fitness/health app home screen: "
            "dozens of overlapping colorful widgets, neon gradient buttons, small crowded icons, multiple "
            "pop-up notification badges, busy overlapping charts and graphs, garish clashing colors (hot "
            "pink, neon yellow, electric blue). A hand holds the phone, slightly blurred, with a faint "
            "reflection of a squinting, fatigued face on the glossy screen glass. Mood: visual overload, "
            "eye strain."
        ),
        "category": "이미지 생성",
        "favorite": False,
        "view_count": 0,
    },
    {
        "title": "CraftFit 광고 씬1 영상 생성 프롬프트 v2 (Sora 2 Pro)",
        "content": (
            "A modern smartphone screen mockup, seen from a slight angle, held by a hand entering from "
            "the bottom-left with a subtle restless micro-jitter. The screen shows an overwhelming, "
            "cluttered fitness/health app home screen: dozens of overlapping colorful widgets (streak "
            "badge, score ring, calorie goal bar, water tracker, heart rate, sleep, weight, achievements, "
            "flash-sale banner, friends leaderboard), neon gradient buttons, small crowded icons, multiple "
            "notification badges pulsing rapidly, garish clashing colors (hot pink, neon yellow, electric "
            "blue, purple). Faintly visible through the glossy screen glass, a blurred reflection of a "
            "person's face, eyes closed, brow tightening as if wincing with fatigue over the 4 seconds. "
            "Camera: static handheld with subtle micro-shake, close-up product shot. Mood: visual "
            "overload, restless. Vertical 9:16 portrait composition, no watermark, no text overlays "
            "beyond the app UI itself."
        ),
        "category": "영상 생성",
        "favorite": False,
        "view_count": 0,
    },
    {
        "title": "LLM 모델 비교 결과 인포그래픽 프롬프트",
        "content": (
            "A clean, modern business infographic comparing 3 AI language models on an email-drafting "
            "task, in a flat vector illustration style with a soft blue and white corporate color "
            "palette.\n\n"
            'Title at top: "LLM Model Comparison — Email Drafting Task"\n\n'
            "A horizontal bar chart showing total scores out of 25:\n"
            '- Claude Sonnet 4.6: 25 points (longest bar, highlighted in green, label "Winner")\n'
            "- Gemini 3.5 Flash: 20 points (medium bar, blue)\n"
            "- ChatGPT: 15 points (shortest bar, gray)\n\n"
            "Below the chart, 5 small icons representing the evaluation criteria: format compliance, "
            "tone fit, instruction accuracy, natural language, extra detail — each as a simple labeled "
            "icon in a row.\n\n"
            "Minimalist, presentation-ready, no real logos or brand marks, plenty of white space, "
            "sans-serif typography, 16:9 aspect ratio."
        ),
        "category": "이미지 생성",
        "favorite": False,
        "view_count": 0,
    },
]


def show_menu():
    print("\n=== 나만의 프롬프트 관리 ===")
    print("1. 프롬프트 추가")
    print("2. 프롬프트 목록")
    print("3. 카테고리별 조회")
    print("4. 프롬프트 검색")
    print("5. 프롬프트 상세 보기")
    print("6. 즐겨찾기 관리")
    print("7. 즐겨찾기 목록")
    print("8. 프롬프트 수정")
    print("9. 프롬프트 삭제")
    print("10. 조회수 Top 목록")
    print("11. JSON으로 저장")
    print("12. JSON 불러오기")
    print("13. 카테고리별 Markdown 내보내기")
    print("0. 종료")
    return input("선택: ").strip()


def show_list(prompt_list):
    print("\n=== 프롬프트 목록 ===")
    if not prompt_list:
        print("등록된 프롬프트가 없습니다.")
        return

    for i, p in enumerate(prompt_list, start=1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. [{p['category']}] {p['title']}{star}")

    print(f"\n총 {len(prompt_list)}개의 프롬프트")


def input_required(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("입력값이 비어있습니다. 다시 입력해주세요.")


def choose_category():
    print("\n카테고리 선택:")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"{i}) {category}")
    choice = input("선택 (직접 입력도 가능): ").strip()

    if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
        return CATEGORIES[int(choice) - 1]
    if choice:
        return choice
    return choose_category()


def add_prompt(prompt_list):
    print("\n=== 프롬프트 추가 ===")
    title = input_required("제목: ")
    content = input_required("내용: ")
    category = choose_category()

    prompt_list.append(
        {
            "title": title,
            "content": content,
            "category": category,
            "favorite": False,
            "view_count": 0,
        }
    )
    print("\n프롬프트가 추가되었습니다!")


def show_by_category(prompt_list):
    print("\n=== 카테고리별 조회 ===")
    for i, category in enumerate(CATEGORIES, start=1):
        print(f"{i}) {category}")
    choice = input("선택: ").strip()

    if not (choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES)):
        print("잘못된 번호입니다.")
        return

    category = CATEGORIES[int(choice) - 1]
    matched = [p for p in prompt_list if p["category"] == category]

    print(f"\n[{category}] 카테고리 프롬프트:")
    if not matched:
        print("해당 카테고리에 프롬프트가 없습니다.")
        return

    for i, p in enumerate(matched, start=1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. {p['title']}{star}")

    print(f"\n총 {len(matched)}개의 프롬프트")


def search_prompt(prompt_list):
    print("\n=== 프롬프트 검색 ===")
    keyword = input("검색어: ").strip()
    matched = [
        p for p in prompt_list
        if keyword.lower() in p["title"].lower() or keyword.lower() in p["content"].lower()
    ]

    print("\n검색 결과:")
    if not matched:
        print("검색 결과가 없습니다.")
        return

    for i, p in enumerate(matched, start=1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. [{p['category']}] {p['title']}{star}")

    print(f"\n{len(matched)}개의 프롬프트를 찾았습니다.")


def get_prompt_by_number(prompt_list, number_text):
    if not number_text.isdigit():
        return None
    index = int(number_text) - 1
    if 0 <= index < len(prompt_list):
        return prompt_list[index]
    return None


def show_detail(prompt_list):
    print("\n=== 프롬프트 상세 보기 ===")
    number_text = input("번호 입력: ").strip()
    p = get_prompt_by_number(prompt_list, number_text)

    if p is None:
        print("잘못된 번호입니다.")
        return

    p["view_count"] += 1

    star = "⭐" if p["favorite"] else "(없음)"
    print("─" * 30)
    print(f"제목: {p['title']}")
    print(f"카테고리: {p['category']}")
    print(f"즐겨찾기: {star}")
    print(f"조회수: {p['view_count']}")
    print("─" * 30)
    print("내용:")
    print(p["content"])
    print("─" * 30)


def toggle_favorite(prompt_list):
    print("\n=== 즐겨찾기 관리 ===")
    number_text = input("프롬프트 번호 입력: ").strip()
    p = get_prompt_by_number(prompt_list, number_text)

    if p is None:
        print("잘못된 번호입니다.")
        return

    p["favorite"] = not p["favorite"]
    if p["favorite"]:
        print(f"\n'{p['title']}' 프롬프트를 즐겨찾기에 추가했습니다!")
    else:
        print(f"\n'{p['title']}' 프롬프트를 즐겨찾기에서 해제했습니다!")


def show_favorites(prompt_list):
    print("\n=== 즐겨찾기 목록 ===")
    favorites = [p for p in prompt_list if p["favorite"]]

    if not favorites:
        print("즐겨찾기한 프롬프트가 없습니다.")
        return

    for i, p in enumerate(favorites, start=1):
        print(f"{i}. [{p['category']}] {p['title']} ⭐")

    print(f"\n총 {len(favorites)}개의 즐겨찾기")


def save_to_json(prompt_list):
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(prompt_list, f, ensure_ascii=False, indent=2)
    print(f"\n'{JSON_FILE}' 파일로 저장되었습니다.")


def load_from_json():
    if not os.path.exists(JSON_FILE):
        print(f"\n'{JSON_FILE}' 파일이 없습니다. 먼저 저장을 진행해주세요.")
        return None

    with open(JSON_FILE, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    print(f"\n'{JSON_FILE}' 파일에서 {len(loaded)}개의 프롬프트를 불러왔습니다.")
    return loaded


def export_markdown_by_category(prompt_list):
    os.makedirs(EXPORT_DIR, exist_ok=True)
    exported_files = []

    for category in CATEGORIES:
        matched = [p for p in prompt_list if p["category"] == category]
        if not matched:
            continue

        file_path = os.path.join(EXPORT_DIR, f"{category}.md")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"# {category}\n\n")
            for p in matched:
                star = " ⭐" if p["favorite"] else ""
                f.write(f"## {p['title']}{star}\n\n")
                f.write(f"{p['content']}\n\n")
        exported_files.append(file_path)

    if not exported_files:
        print("\n내보낼 프롬프트가 없습니다.")
        return

    print(f"\n'{EXPORT_DIR}/' 폴더에 {len(exported_files)}개의 카테고리별 Markdown 파일을 내보냈습니다.")


def edit_prompt(prompt_list):
    print("\n=== 프롬프트 수정 ===")
    number_text = input("수정할 프롬프트 번호 입력: ").strip()
    p = get_prompt_by_number(prompt_list, number_text)

    if p is None:
        print("잘못된 번호입니다.")
        return

    print("변경하지 않으려면 그냥 Enter를 누르세요.")
    new_title = input(f"제목 [{p['title']}]: ").strip()
    new_content = input(f"내용 [{p['content'][:20]}...]: ").strip()

    if new_title:
        p["title"] = new_title
    if new_content:
        p["content"] = new_content

    print("\n프롬프트가 수정되었습니다!")


def delete_prompt(prompt_list):
    print("\n=== 프롬프트 삭제 ===")
    number_text = input("삭제할 프롬프트 번호 입력: ").strip()
    p = get_prompt_by_number(prompt_list, number_text)

    if p is None:
        print("잘못된 번호입니다.")
        return

    confirm = input(f"'{p['title']}' 프롬프트를 삭제할까요? (y/n): ").strip().lower()
    if confirm == "y":
        prompt_list.remove(p)
        print("\n프롬프트가 삭제되었습니다.")
    else:
        print("\n삭제를 취소했습니다.")


def show_top_viewed(prompt_list, top_n=5):
    print("\n=== 조회수 Top 목록 ===")
    if not prompt_list:
        print("등록된 프롬프트가 없습니다.")
        return

    ranked = sorted(prompt_list, key=lambda p: p["view_count"], reverse=True)[:top_n]
    for i, p in enumerate(ranked, start=1):
        star = " ⭐" if p["favorite"] else ""
        print(f"{i}. [{p['category']}] {p['title']}{star} - 조회수 {p['view_count']}")


def main():
    while True:
        choice = show_menu()

        if choice == "0":
            print("프로그램을 종료합니다.")
            break
        elif choice == "1":
            add_prompt(prompts)
        elif choice == "2":
            show_list(prompts)
        elif choice == "3":
            show_by_category(prompts)
        elif choice == "4":
            search_prompt(prompts)
        elif choice == "5":
            show_detail(prompts)
        elif choice == "6":
            toggle_favorite(prompts)
        elif choice == "7":
            show_favorites(prompts)
        elif choice == "8":
            edit_prompt(prompts)
        elif choice == "9":
            delete_prompt(prompts)
        elif choice == "10":
            show_top_viewed(prompts)
        elif choice == "11":
            save_to_json(prompts)
        elif choice == "12":
            loaded = load_from_json()
            if loaded is not None:
                prompts[:] = loaded
        elif choice == "13":
            export_markdown_by_category(prompts)
        else:
            print("잘못된 입력입니다. 메뉴에 있는 번호를 입력해주세요.")


if __name__ == "__main__":
    main()
