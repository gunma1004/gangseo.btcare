from pathlib import Path
from datetime import date
import html

SITE_URL = "https://gangseo-btcare.pages.dev"
SITE_NAME = "강서뷰티정보"
REGION_NAME = "강서구"
DISTRICTS = [
    ("deungchon", "등촌동", "등촌역·등촌1~3동 인근 주거 생활권의 보습·두피·데일리 케어 가이드입니다."),
    ("hwagok", "화곡동", "화곡역·까치산역 주변 주거 밀집 지역의 환절기 피부·바디 관리 가이드입니다."),
    ("magok", "마곡동", "마곡지구·마곡나루역 업무 및 주거 환경에 맞춘 컨디션·보습 관리 가이드입니다."),
    ("balsan", "발산동", "발산역 일대 출퇴근·생활 동선에 맞춘 피부 진정 및 바디 리듬 관리 가이드입니다."),
    ("gayang", "가양동", "가양역·한강 인근 주거 생활권의 수분 유지 및 두피·모발 케어 가이드입니다."),
    ("yeomchang", "염창동", "염창역 일대 생활 환경과 계절 변화에 따른 피부·바디 관리 가이드입니다."),
    ("banghwa", "방화동", "방화역·개화산 인근 생활권의 건조 완화 및 일상 케어 가이드입니다."),
]
TODAY = date.today().isoformat()
OUT_DIR = Path("dist")

# 나중에 새 카테고리를 추가할 때는 이 리스트에 항목만 추가하세요.
CATEGORIES = [
    {
        "slug": "skin-care",
        "name": "스킨케어 가이드",
        "order": 1,
        "enabled": True,
        "description": f"{REGION_NAME} 생활 환경과 계절 변화를 고려한 피부 보습 루틴, 세안 습관, 장벽 관리 정보성 가이드입니다.",
    },
    {
        "slug": "body-care",
        "name": "바디케어 가이드",
        "order": 2,
        "enabled": True,
        "description": f"{REGION_NAME} 일상 속 건조 부위 보습, 장시간 활동 후 바디 컨디션 관리 습관을 다룬 정보성 가이드입니다.",
    },
    {
        "slug": "hair-scalp",
        "name": "헤어·두피 케어",
        "order": 3,
        "enabled": True,
        "description": f"{REGION_NAME} 환경에서의 두피 클렌징 습관, 모발 손상 예방, 열기구 사용 시 관리 기준을 정리한 정보성 가이드입니다.",
    },
]

# 정보성 글 목록 (각 글마다 고유 slug와 구조화된 섹션을 제공합니다.)
ARTICLES = [
    {
        "category_slug": "skin-care",
        "slug": "barrier-moisture-routine",
        "title": f"{REGION_NAME} 환절기 속당김이 느껴질 때 점검할 기초 보습 순서",
        "summary": f"{REGION_NAME} 일교차와 실내외 습도 변화로 피부 속당김이 나타날 때 세안 직후 보습 단계와 제형을 점검하는 기본 기준을 정리했습니다.",
        "districts": ["deungchon", "hwagok", "magok"],
        "sections": [
            (
                "왜 환절기에 속당김이 쉽게 나타날까",
                "계절이 바뀌며 실내외 온도 차와 건조한 공기가 이어지면 피부 표면의 수분이 빠르게 빠져나갈 수 있습니다. 수분 부족이 누적되면 겉은 번들거리면서도 속이 당기는 느낌이 생기기 쉽습니다.",
            ),
            (
                "기초 보습 단계 점검 포인트",
                "세안 후 물기가 완전히 마르기 전에 수분 위주의 제품으로 기본 수분을 채우고, 이어서 유·수분 균형을 잡아주는 로션이나 크림으로 수분 증발을 줄이는 순서가 기본입니다. 건조도가 높은 부위에는 소량을 덧발라 균형을 맞춥니다.",
            ),
            (
                "관리 시 함께 살펴볼 생활 습관",
                "실내 난방이나 냉방 바람을 직접 쐬는 환경을 줄이고, 미지근한 물로 짧게 세안하는 습관을 병행하면 기초 보습 유지에 도움이 됩니다.",
            ),
        ],
    },
    {
        "category_slug": "skin-care",
        "slug": "cleansing-temperature-habit",
        "title": f"민감해진 피부 컨디션을 위한 세안 온도와 클렌징 습관 ({REGION_NAME} 케어)",
        "summary": "피부가 예민해졌을 때 피해야 할 세안 습관과 자극을 줄이기 위한 클렌징 기본 원칙을 안내합니다.",
        "districts": ["balsan", "gayang", "yeomchang"],
        "sections": [
            (
                "세안 온도가 중요한 이유",
                "너무 뜨거운 물은 피부 유분막을 과도하게 씻어내 건조와 자극을 유발할 수 있고, 지나치게 찬물은 노폐물 세정력이 떨어질 수 있습니다. 체온보다 살짝 낮은 미지근한 물이 무난합니다.",
            ),
            (
                "클렌징 과정에서의 마찰 줄이기",
                "세정제는 손바닥에서 충분히 거품을 낸 뒤 손끝으로 가볍게 롤링하고, 헹굼은 잔여물이 남지 않도록 꼼꼼히 하되 수건으로 문지르지 않고 가볍게 눌러 물기를 제거하는 것이 좋습니다.",
            ),
            (
                "주의할 점",
                "피부 컨디션이 불안정할 때는 스크럽이나 각질 제거 빈도를 줄이고, 단순하고 자극이 적은 세안 루틴을 유지하는 편이 안전합니다.",
            ),
        ],
    },
    {
        "category_slug": "body-care",
        "slug": "dry-spot-body-care",
        "title": f"건조해지기 쉬운 팔꿈치·뒤꿈치 부위 바디케어 루틴 | {REGION_NAME} 데일리 케어",
        "summary": "각질이 두꺼워지고 건조해지기 쉬운 팔꿈치와 뒤꿈치 부위의 관리 순서와 보습 팁을 정리했습니다.",
        "districts": ["hwagok", "banghwa"],
        "sections": [
            (
                "특정 부위가 더 쉽게 건조해지는 이유",
                "팔꿈치와 뒤꿈치는 피지선 분포가 적거나 외부 마찰·압력이 잦아 수분이 쉽게 부족해지는 부위입니다. 방치하면 거칠어짐과 각질 축적이 심해질 수 있습니다.",
            ),
            (
                "보습 중심 관리 방법",
                "샤워나 목욕 후 물기가 살짝 남은 상태에서 보습력이 높은 바디크림이나 밤 타입 제품을 충분히 바르고 흡수시키는 것이 기본입니다. 취침 전 집중 보습을 더하면 건조 완화에 도움이 됩니다.",
            ),
            (
                "각질 관리 시 주의사항",
                "거친 도구로 무리하게 각질을 깎아내면 오히려 상처나 자극이 생길 수 있으므로, 자극을 최소화하면서 보습을 꾸준히 유지하는 접근이 권장됩니다.",
            ),
        ],
    },
    {
        "category_slug": "body-care",
        "slug": "daily-body-recovery-tip",
        "title": f"장시간 앉아 있거나 서 있는 날 이후 바디 컨디션 관리 팁 ({REGION_NAME})",
        "summary": "일상에서 같은 자세를 오래 유지한 날 이후 바디 긴장을 풀고 회복 리듬을 잡기 위한 실용적 팁입니다.",
        "districts": ["magok", "balsan", "deungchon"],
        "sections": [
            (
                "동일 자세 유지가 남기는 부담",
                "업무나 이동 등으로 오랜 시간 앉아 있거나 서 있으면 어깨, 목, 허리, 다리 주변의 긴장이 쌓여 뻐근함과 피로감을 느끼기 쉽습니다.",
            ),
            (
                "일상 속 가벼운 관리 루틴",
                "틈틈이 자리에서 일어나 목·어깨·종아리 스트레칭을 하고, 따뜻한 샤워나 반신욕·족욕 등으로 몸의 긴장을 완화하는 습관이 도움이 됩니다.",
            ),
            (
                "지속적인 컨디션 유지를 위한 기준",
                "무리한 강도의 동작을 갑자기 하기보다 편안한 호흡과 함께 가벼운 움직임을 규칙적으로 이어가는 것이 중요합니다.",
            ),
        ],
    },
    {
        "category_slug": "hair-scalp",
        "slug": "scalp-shampoo-massage",
        "title": f"두피 유·수분 균형을 위한 올바른 샴푸와 두피 마사지법 ({REGION_NAME} 헤어·두피)",
        "summary": "두피 청결 유지와 자극 완화를 위해 샴푸 전후에 체크해야 할 단계별 관리 정보를 담았습니다.",
        "districts": ["gayang", "yeomchang", "deungchon"],
        "sections": [
            (
                "샴푸 전 준비 단계",
                "머리를 감기 전 빗질로 엉킴과 먼지를 가볍게 정리하고, 미온수로 두피와 모발을 충분히 적시면 세정 효율을 높이고 마찰을 줄일 수 있습니다.",
            ),
            (
                "두피 마사지와 세정 원칙",
                "손톱이 아닌 지문 끝부분을 사용해 두피를 부드럽게 누르듯 마사지하며 세정하고, 세정제 잔여물이 남지 않도록 두피 안쪽까지 충분히 헹궈냅니다.",
            ),
            (
                "건조 마무리 팁",
                "샴푸 후에는 두피가 습한 상태로 오래 방치되지 않도록 두피부터 먼저 말린 뒤 모발 끝을 정리하는 것이 좋습니다.",
            ),
        ],
    },
    {
        "category_slug": "hair-scalp",
        "slug": "heat-styling-protection",
        "title": f"드라이기·고데기 사용 시 모발 손상을 줄이는 관리 습관 ({REGION_NAME})",
        "summary": "열 스타일링 기기를 사용할 때 모발 건조도와 열 노출을 관리해 손상을 줄이는 방법을 정리했습니다.",
        "districts": ["magok", "hwagok", "banghwa"],
        "sections": [
            (
                "열기구 사용 전 확인해야 할 점",
                "젖은 모발 상태에서 고온의 열기구를 바로 사용하면 모발 내부 수분이 급격히 팽창하며 손상이 커질 수 있으므로, 먼저 기본 건조를 마친 뒤 사용하는 것이 좋습니다.",
            ),
            (
                "온도와 사용 시간 조절",
                "한 부위에 열을 오래 머무르게 하지 않고, 필요한 만큼만 적정 온도로 짧게 스타일링하는 습관이 모발결 보호에 유리합니다.",
            ),
            (
                "스타일링 이후 케어 습관",
                "열 사용 후에는 모발 끝부분 중심으로 에센스나 트리트먼트를 활용해 건조함을 보완해 주는 것이 좋습니다.",
            ),
        ],
    },
    {
        "category_slug": "skin-care",
        "slug": "sunscreen-selection-and-reapply",
        "title": f"자외선 차단제 선택과 덧바르기 기준: {REGION_NAME} 일상 체크포인트",
        "summary": "야외 활동이나 창가 생활이 잦을 때 자외선 차단제를 고르고 유지하는 데 참고할 기본 기준을 정리했습니다.",
        "districts": ["magok", "gayang", "banghwa"],
        "sections": [
            (
                "왜 자외선 관리가 중요할까",
                "자외선은 계절이나 날씨와 무관하게 피부 광노화와 색소 침착, 건조감에 영향을 줄 수 있습니다. 흐린 날이나 실내 창가 근처라도 장시간 노출되면 관리가 필요할 수 있습니다.",
            ),
            (
                "사용량과 덧바르기 기준",
                "제품 설명에 안내된 적정량을 고르게 펴 바르고, 땀이나 피지 분비, 옷·수건과의 마찰이 많은 날에는 시간 간격을 두고 덧바르는 습관이 도움이 됩니다.",
            ),
            (
                "클렌징과 주의사항",
                "자외선 차단제를 사용한 날 저녁에는 세정 잔여물이 남지 않도록 꼼꼼히 세안하되, 피부에 자극이 느껴질 때는 성분을 단순화하고 순한 세정 루틴을 유지하는 것이 좋습니다.",
            ),
        ],
    },
    {
        "category_slug": "skin-care",
        "slug": "gentle-exfoliation-cycle",
        "title": f"각질 케어 주기와 방법: 자극을 줄이는 관리 원칙 ({REGION_NAME} 스킨케어)",
        "summary": "피부 표면이 거칠거나 메이크업 밀착이 떨어질 때 과도한 자극 없이 각질을 관리하는 방법을 안내합니다.",
        "districts": ["deungchon", "gayang", "balsan"],
        "sections": [
            (
                "각질이 쌓였다고 느껴질 때의 원인",
                "피부 재생 주기가 흐트러지거나 건조함이 누적되면 각질이 고르게 탈락하지 못해 푸석하고 거친 느낌이 날 수 있습니다.",
            ),
            (
                "자극을 줄인 관리 접근",
                "물리적 스크럽을 세게 문지르기보다 순한 필링 성분이나 부드러운 보습 관리로 피부 장벽 손상을 피하는 것이 우선입니다. 주 1~2회 이내로 빈도를 제한하고, 관리 직후에는 보습을 평소보다 신경 써서 채워줍니다.",
            ),
            (
                "피해야 할 습관",
                "따가움이나 붉은 기가 있는 상태에서 반복적으로 각질을 제거하면 피부 보호막이 약해질 수 있으므로 휴식기를 갖는 편이 안전합니다.",
            ),
        ],
    },
    {
        "category_slug": "body-care",
        "slug": "post-shower-body-moisture-timing",
        "title": f"샤워 후 바디 보습 타이밍: 수분 증발을 줄이는 습관 ({REGION_NAME})",
        "summary": "샤워 뒤 피부가 급격히 건조해지는 것을 막기 위해 보습제를 바르는 시점과 방법을 정리했습니다.",
        "districts": ["hwagok", "yeomchang", "banghwa"],
        "sections": [
            (
                "샤워 직후 건조해지는 이유",
                "물이 피부 표면에서 증발하면서 원래 있던 수분까지 함께 날아갈 수 있습니다. 특히 온수 샤워 후에는 유·수분 균형이 일시적으로 흔들리기 쉽습니다.",
            ),
            (
                "실천 가능한 보습 순서",
                "물기를 수건으로 가볍게 두드려 닦아낸 뒤, 피부가 완전히 마르기 전에 바디로션이나 바디크림을 바르는 것이 좋습니다. 건조감이 큰 부위에는 한 번 더 덧발라 흡수시킵니다.",
            ),
            (
                "제형 선택 팁",
                "산뜻한 사용감을 원할 때는 로션 타입을, 건조가 심한 계절이나 부위에는 유분감이 있는 크림·밤 타입을 상황에 맞게 조합해 보세요.",
            ),
        ],
    },
    {
        "category_slug": "body-care",
        "slug": "seasonal-body-condition-balance",
        "title": f"계절 변화에 따른 {REGION_NAME} 바디 컨디션·보습 밸런스 관리",
        "summary": "냉난방 기기 사용과 기온 변화로 바디 피부가 푸석해질 때 일상에서 실천할 관리 팁입니다.",
        "districts": ["magok", "deungchon", "gayang"],
        "sections": [
            (
                "환경 변화가 바디에 미치는 영향",
                "여름철 냉방 바람이나 겨울철 난방 공기는 실내 습도를 낮춰 팔·다리·등 등 바디 피부의 수분을 쉽게 빼앗습니다.",
            ),
            (
                "일상 관리 루틴",
                "실내 적정 습도를 유지하고, 미지근한 물로 짧게 샤워한 뒤 전신 보습을 빠뜨리지 않는 것이 기본입니다. 외출 후에는 통풍이 잘되고 자극이 적은 옷차림으로 갈아입어 컨디션을 관리합니다.",
            ),
            (
                "주의할 점",
                "가려움이 느껴질 때 긁는 행동은 피부 장벽을 더 손상시킬 수 있으므로 보습제를 충분히 바르고 자극 요인을 줄이는 접근이 권장됩니다.",
            ),
        ],
    },
    {
        "category_slug": "hair-scalp",
        "slug": "rinse-and-drying-scalp-habit",
        "title": f"헹굼과 건조 습관이 두피 컨디션에 미치는 영향 ({REGION_NAME} 두피 가이드)",
        "summary": "샴푸 이후 헹굼 정도와 말리는 순서가 두피 쾌적함과 모발 상태에 어떤 영향을 주는지 살펴봅니다.",
        "districts": ["balsan", "hwagok", "yeomchang"],
        "sections": [
            (
                "세정 잔여물과 습기가 남을 때",
                "샴푸나 트리트먼트 잔여물이 두피에 남거나 젖은 두피가 오래 유지되면 불쾌감이나 유·수분 불균형이 생기기 쉽습니다.",
            ),
            (
                "올바른 헹굼·건조 절차",
                "세정제를 바른 시간보다 더 여유 있게 미온수로 헹궈내고, 수건으로 비비지 않고 누른 뒤 헤어드라이어로 두피 속부터 먼저 말려줍니다.",
            ),
            (
                "열 조절 팁",
                "두피가 어느 정도 마른 후에는 미풍이나 중간 온도로 모발 결을 따라 말리면 열 스트레스를 줄이는 데 도움이 됩니다.",
            ),
        ],
    },
    {
        "category_slug": "hair-scalp",
        "slug": "post-perm-dye-hair-care",
        "title": f"잦은 펌·염색 이후 모발 건조와 손상 관리 가이드 ({REGION_NAME})",
        "summary": "시술 후 푸석해지고 엉킴이 잦아진 모발을 일상에서 관리할 때 체크해야 할 기본 포인트를 정리했습니다.",
        "districts": ["deungchon", "magok", "banghwa"],
        "sections": [
            (
                "시술 후 모발 변화",
                "염색이나 펌 과정은 모발 구조와 큐티클 상태에 변화를 주어 건조함, 푸석함, 엉킴이 쉽게 나타날 수 있습니다.",
            ),
            (
                "일상 케어 방법",
                "모발 끝부분 중심으로 트리트먼트나 헤어 에센스를 꾸준히 사용하고, 젖은 상태에서 빗질할 때는 굵은 빗으로 끝에서부터 조심스럽게 풀어줍니다.",
            ),
            (
                "추가 손상 방지",
                "시술 직후에는 고온의 열기구 사용 빈도를 줄이고, 모발 보호 케어를 병행하며 컨디션 회복을 돕는 것이 좋습니다.",
            ),
        ],
    },
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def normalize_path(path: str) -> str:
    if not path or path == "/":
        return "/"
    return "/" + path.strip("/") + "/"


def build_url(path: str) -> str:
    base = SITE_URL.rstrip("/")
    norm = normalize_path(path)
    return f"{base}/" if norm == "/" else f"{base}{norm}"


def active_categories() -> list[dict]:
    return sorted(
        [c for c in CATEGORIES if c.get("enabled", True)],
        key=lambda c: c.get("order", 999),
    )


def category_map() -> dict[str, dict]:
    return {c["slug"]: c for c in CATEGORIES}


def district_map() -> dict[str, tuple[str, str]]:
    return {slug: (name, desc) for slug, name, desc in DISTRICTS}


def render_nav(active_slug: str | None = None) -> str:
    items = [
        f'<a href="/" class="nav-link{" active" if active_slug == "home" else ""}">홈</a>'
    ]
    for cat in active_categories():
        slug = cat["slug"]
        is_active = " active" if active_slug == slug else ""
        items.append(f'<a href="/{slug}/" class="nav-link{is_active}">{esc(cat["name"])}</a>')
    for d_slug, d_name, _ in DISTRICTS:
        d_path_key = f"area-{d_slug}"
        is_active = " active" if active_slug == d_path_key else ""
        items.append(
            f'<a href="/areas/{d_slug}/" class="nav-link{is_active}">{esc(REGION_NAME)} {esc(d_name)}</a>'
        )
    return "\n        ".join(items)


def render_layout(
    *,
    title: str,
    description: str,
    canonical_path: str,
    active_nav: str,
    body_html: str,
) -> str:
    canonical_url = build_url(canonical_path)
    nav_html = render_nav(active_nav)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}" />
  <link rel="canonical" href="{esc(canonical_url)}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="{esc(SITE_NAME)}" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(description)}" />
  <meta property="og:url" content="{esc(canonical_url)}" />
  <style>
    :root {{
      --bg: #f8fafc;
      --surface: #ffffff;
      --text: #0f172a;
      --muted: #475569;
      --accent: #0f766e;
      --accent-soft: #f0fdfa;
      --border: #e2e8f0;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans KR", sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.7;
    }}
    a {{ color: inherit; text-decoration: none; }}
    header {{
      background: var(--surface);
      border-bottom: 1px solid var(--border);
    }}
    .container {{
      max-width: 960px;
      margin: 0 auto;
      padding: 24px 20px;
    }}
    .brand {{ font-size: 1.45rem; font-weight: 700; letter-spacing: -0.02em; }}
    .brand-sub {{ color: var(--muted); font-size: 0.92rem; margin-top: 4px; }}
    nav {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 16px;
    }}
    .nav-link {{
      padding: 7px 14px;
      border-radius: 999px;
      border: 1px solid var(--border);
      font-size: 0.9rem;
      color: var(--text);
      background: var(--surface);
    }}
    .nav-link.active {{
      background: var(--accent);
      border-color: var(--accent);
      color: #ffffff;
      font-weight: 600;
    }}
    .hero, .box {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 22px;
      margin-bottom: 24px;
    }}
    .hero h1, .cat-header h1, .article-header h1 {{
      font-size: 1.55rem;
      line-height: 1.35;
      margin-bottom: 10px;
    }}
    .hero p, .cat-header p, .article-summary {{
      color: var(--muted);
      font-size: 0.96rem;
    }}
    .section-title {{
      font-size: 1.15rem;
      margin-bottom: 14px;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
      gap: 16px;
      margin-bottom: 28px;
    }}
    .card {{
      display: block;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px;
    }}
    .card:hover {{ border-color: var(--accent); }}
    .badge {{
      display: inline-block;
      font-size: 0.78rem;
      font-weight: 600;
      color: var(--accent);
      background: var(--accent-soft);
      padding: 3px 9px;
      border-radius: 999px;
      margin-bottom: 10px;
    }}
    .card h2, .card h3 {{ font-size: 1.06rem; margin-bottom: 8px; line-height: 1.4; }}
    .card p {{ font-size: 0.92rem; color: var(--muted); }}
    .article-body section {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 16px;
    }}
    .article-body h2 {{ font-size: 1.12rem; margin-bottom: 8px; }}
    .article-body p {{ color: var(--text); font-size: 0.96rem; }}
    footer {{
      border-top: 1px solid var(--border);
      background: var(--surface);
      color: var(--muted);
      font-size: 0.85rem;
      text-align: center;
      padding: 24px 20px;
      margin-top: 32px;
    }}
  </style>
</head>
<body>
  <header>
    <div class="container" style="padding-top: 20px; padding-bottom: 20px;">
      <div class="brand"><a href="/">{esc(SITE_NAME)}</a></div>
      <div class="brand-sub">{esc(REGION_NAME)} · 피부·바디·헤어 뷰티·케어 정보성 가이드</div>
      <nav aria-label="주요 카테고리 및 지역">
        {nav_html}
      </nav>
    </div>
  </header>

  <main class="container">
    {body_html}
  </main>

  <footer>
    {esc(SITE_NAME)} ({esc(REGION_NAME)}) · 일반 정보성 케어 가이드 제공 사이트
  </footer>
</body>
</html>
"""


def write_file(rel_path: str, content: str) -> None:
    target = OUT_DIR / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def build() -> None:
    if OUT_DIR.exists():
        for p in sorted(OUT_DIR.rglob("*"), reverse=True):
            if p.is_file():
                p.unlink()
            elif p.is_dir():
                p.rmdir()

    cats = active_categories()
    cat_lookup = category_map()
    dist_lookup = district_map()
    urls: list[str] = [build_url("/")]

    # 1. 홈 페이지
    cat_cards = []
    for c in cats:
        cat_cards.append(
            f"""
            <a href="/{esc(c['slug'])}/" class="card">
              <span class="badge">{esc(REGION_NAME)} 카테고리</span>
              <h2>{esc(c['name'])}</h2>
              <p>{esc(c['description'])}</p>
            </a>
            """
        )

    area_cards = []
    for d_slug, d_name, d_desc in DISTRICTS:
        area_path = f"/areas/{d_slug}/"
        area_cards.append(
            f"""
            <a href="{esc(area_path)}" class="card">
              <span class="badge">{esc(REGION_NAME)} 동별 가이드</span>
              <h3>{esc(REGION_NAME)} {esc(d_name)}</h3>
              <p>{esc(d_desc)}</p>
            </a>
            """
        )

    latest_cards = []
    for art in ARTICLES:
        c_info = cat_lookup.get(art["category_slug"], {"name": art["category_slug"]})
        art_url = f"/{art['category_slug']}/{art['slug']}/"
        latest_cards.append(
            f"""
            <a href="{esc(art_url)}" class="card">
              <span class="badge">{esc(c_info['name'])}</span>
              <h3>{esc(art['title'])}</h3>
              <p>{esc(art['summary'])}</p>
            </a>
            """
        )

    home_body = f"""
    <section class="hero">
      <h1>{esc(REGION_NAME)} 피부·바디·헤어 케어 정보 가이드</h1>
      <p>{esc(REGION_NAME)} 생활 환경과 계절 변화에 맞춰 참고할 수 있는 피부 기초 관리, 바디 컨디션 케어, 두피·모발 관리 정보를 정리한 페이지입니다.</p>
    </section>

    <section>
      <h2 class="section-title">{esc(REGION_NAME)} 주요 케어 카테고리</h2>
      <div class="grid">
        {''.join(cat_cards)}
      </div>
    </section>

    <section>
      <h2 class="section-title">{esc(REGION_NAME)} 동별 케어 페이지</h2>
      <div class="grid">
        {''.join(area_cards)}
      </div>
    </section>

    <section>
      <h2 class="section-title">정보성 가이드 모음</h2>
      <div class="grid">
        {''.join(latest_cards)}
      </div>
    </section>
    """
    write_file(
        "index.html",
        render_layout(
            title=f"{SITE_NAME} | {REGION_NAME} 피부·바디·헤어 케어 정보 가이드",
            description=f"{REGION_NAME} 및 주요 동별 피부, 바디, 헤어 관리에 도움이 되는 정보성 가이드를 제공합니다.",
            canonical_path="/",
            active_nav="home",
            body_html=home_body,
        ),
    )

    # 2. 카테고리 페이지 및 개별 정보성 글 페이지
    for c in cats:
        c_slug = c["slug"]
        c_name = c["name"]
        c_path = f"/{c_slug}/"
        urls.append(build_url(c_path))

        cat_articles = [a for a in ARTICLES if a["category_slug"] == c_slug]
        art_cards = []
        for art in cat_articles:
            a_path = f"/{c_slug}/{art['slug']}/"
            urls.append(build_url(a_path))
            art_cards.append(
                f"""
                <a href="{esc(a_path)}" class="card">
                  <span class="badge">{esc(c_name)}</span>
                  <h2>{esc(art['title'])}</h2>
                  <p>{esc(art['summary'])}</p>
                </a>
                """
            )

            sections_html = []
            for heading, paragraph in art["sections"]:
                sections_html.append(
                    f"""
                    <section>
                      <h2>{esc(heading)}</h2>
                      <p>{esc(paragraph)}</p>
                    </section>
                    """
                )

            related_area_names = [
                f"{REGION_NAME} {dist_lookup[ds][0]}"
                for ds in art.get("districts", [])
                if ds in dist_lookup
            ]
            area_line = ""
            if related_area_names:
                area_line = f'<p class="article-summary" style="margin-top:8px;">관련 지역: {esc(", ".join(related_area_names))}</p>'

            article_body = f"""
            <article class="article-body">
              <div class="box article-header">
                <span class="badge">{esc(c_name)} · {esc(REGION_NAME)}</span>
                <h1>{esc(art['title'])}</h1>
                <p class="article-summary">{esc(art['summary'])}</p>
                {area_line}
              </div>
              {''.join(sections_html)}
            </article>
            """
            write_file(
                f"{c_slug}/{art['slug']}/index.html",
                render_layout(
                    title=f"{art['title']} | {c_name} - {SITE_NAME}",
                    description=art["summary"],
                    canonical_path=a_path,
                    active_nav=c_slug,
                    body_html=article_body,
                ),
            )

        cat_body = f"""
        <section class="box cat-header">
          <h1>{esc(c_name)} ({esc(REGION_NAME)})</h1>
          <p>{esc(c['description'])}</p>
        </section>
        <section>
          <h2 class="section-title">{esc(c_name)} 글 목록</h2>
          <div class="grid">
            {''.join(art_cards)}
          </div>
        </section>
        """
        write_file(
            f"{c_slug}/index.html",
            render_layout(
                title=f"{c_name} ({esc(REGION_NAME)}) | {SITE_NAME}",
                description=c["description"],
                canonical_path=c_path,
                active_nav=c_slug,
                body_html=cat_body,
            ),
        )

    # 3. 동별 하위 페이지 생성 (/areas/{d_slug}/index.html)
    for d_slug, d_name, d_desc in DISTRICTS:
        d_path = f"/areas/{d_slug}/"
        urls.append(build_url(d_path))

        matched_articles = [a for a in ARTICLES if d_slug in a.get("districts", [])]
        if not matched_articles:
            matched_articles = ARTICLES

        d_cards = []
        for art in matched_articles:
            c_info = cat_lookup.get(art["category_slug"], {"name": art["category_slug"]})
            a_path = f"/{art['category_slug']}/{art['slug']}/"
            d_cards.append(
                f"""
                <a href="{esc(a_path)}" class="card">
                  <span class="badge">{esc(c_info['name'])} · {esc(d_name)}</span>
                  <h2>{esc(art['title'])}</h2>
                  <p>{esc(art['summary'])}</p>
                </a>
                """
            )

        area_body = f"""
        <section class="box cat-header">
          <h1>{esc(REGION_NAME)} {esc(d_name)} 케어 가이드</h1>
          <p>{esc(d_desc)}</p>
        </section>
        <section>
          <h2 class="section-title">{esc(REGION_NAME)} {esc(d_name)} 관련 가이드</h2>
          <div class="grid">
            {''.join(d_cards)}
          </div>
        </section>
        """
        write_file(
            f"areas/{d_slug}/index.html",
            render_layout(
                title=f"{REGION_NAME} {d_name} 케어 가이드 | {SITE_NAME}",
                description=d_desc,
                canonical_path=d_path,
                active_nav=f"area-{d_slug}",
                body_html=area_body,
            ),
        )

    # 4. sitemap.xml 및 robots.txt 생성
    sitemap_entries = "\n".join(
        f"  <url>\n    <loc>{esc(u)}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>"
        for u in urls
    )
    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_entries}
</urlset>
"""
    write_file("sitemap.xml", sitemap_xml)

    robots_txt = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL.rstrip('/')}/sitemap.xml
"""
    write_file("robots.txt", robots_txt)
    print(f"빌드 완료: 총 {len(urls)}개 URL 생성됨 -> {OUT_DIR.resolve()}")


if __name__ == "__main__":
    build()