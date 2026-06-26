# -*- coding: utf-8 -*-
"""Словарь маркеров инцел-дискурса для лексической (без БЯМ) разметки корпуса.

Каждый признак задан списком регулярных выражений по русскоязычной лексике
2ch/arhivach/woman.ru. Это грубый детектор: даёт ложные срабатывания и пропуски,
служит для описательной статистики и как baseline для сверки с БЯМ.

Ключи признаков совпадают с docs/codebook.md (слой 3, 19 признаков) и
тегами субъективных причин (слой 2).
"""
import re

# --- 19 признаков реестра (перенос англоязычных моделей) ---
FEATURE_MARKERS = {
    # Блок A. Депривация и идентичность
    "def_involuntary_celibate": [
        r"никогда не было (девушк|отношени|секс|бабы|тни)",
        r"вынужденн\w* (целиб|воздержан)", r"невольн\w* воздержан",
        r"не было\b.{0,15}\b(секс|близост|отношени)", r"\bдевственник",
    ],
    "self_identification": [
        r"\bя инцел", r"\bмы,? инцел", r"таки[ей] как я инцел", r"\bинцел(?:а|ы|ом|ов)?\b.{0,20}\bя\b",
    ],
    "time_criterion": [
        r"\b\d{1,2}\s*(?:лет|года?)\b.{0,25}(?:без|нет|не было).{0,15}(?:секс|девушк|отношени)",
        r"(?:уже|вот)\s*\d+\s*(?:лет|года?).{0,20}(?:один|без)",
    ],
    "need_intimacy": [
        r"хочу (?:любв|тепл|обнима|отношени|чтобы меня люб|просто)",
        r"нужн\w* (?:любов|близост|тепл|кто-то рядом)", r"одиноко\b", r"хочется тепла",
    ],
    # Блок B. Психология и здоровье
    "suicidality": [
        r"\bвыпил(?:ит|юс|ил|ыва)\w*", r"\bсуицид", r"покончить с собой",
        r"не хочу жить", r"свести счёты", r"\bповеситься\b", r"\bсдохнуть\b", r"лучше бы (?:сдох|умер)",
    ],
    "rejection_sensitivity": [
        r"страх отказа", r"боюсь (?:подойти|познаком|отказ|подкат)", r"не могу подойти",
        r"\bотошьют\b", r"боязнь отверж", r"\bзастенчив",
    ],
    "social_isolation": [
        r"нет друзей", r"\bодиночеств", r"\bизоляц", r"никому не нужен", r"ни с кем не общаюсь",
        r"\bзатворник", r"\bхикк", r"сижу дома",
    ],
    "autism_neuroticism": [
        r"\bаутизм", r"\bаутист", r"\bРАС\b", r"\bшизоид", r"\bсдвг\b", r"социофоб", r"\bневроз",
        r"социальн\w* тревожн",
    ],
    "self_blame": [
        r"я сам виноват", r"со мной что-то не так", r"я (?:дефект|неполноцен|ущербн|никчёмн)",
        r"\bлузер\b", r"я (?:урод|всратый|никто|мусор|ничтожество)", r"\bомежк",
    ],
    "therapy_distrust": [
        r"психолог не помог", r"психотерап\w* (?:бесполезн|развод|не помог)",
        r"\bтаблетки не помог", r"шарлатан\w* психолог", r"к мозгоправу", r"антидепрессант\w* (?:не|без)",
    ],
    # Блок C. Социально-бытовое и внешность
    "bullying_history": [
        r"\bбуллинг", r"\bтравил", r"\bтравл", r"издевал\w* в школе", r"\bдразнил", r"\bунижал\w* в школе",
        r"в школе.{0,20}(?:изгой|омег|чмо|бил)",
    ],
    "material_status": [
        r"\bзарплат", r"\bдоход", r"\bденег нет", r"нет (?:денег|работы|жиль|квартир)", r"\bнищеброд",
        r"\bнищий\b", r"\d+\s*к\b.{0,15}(?:в месяц|зп|зарплат)", r"живу с родител", r"снимать (?:кв|квартир)",
    ],
    "physical_self_assessment": [
        r"\bрост\b.{0,10}\d{2,3}", r"\b1[5-9]\d\s*см", r"\bчелюст", r"\bмаксилл", r"\bподбородк",
        r"\bскул", r"\bлицо\b.{0,15}(?:всрат|урод|кривое|страшн)", r"\bвсратый\b", r"\bнизкий\b.{0,10}рост",
        r"\bлысею\b", r"\bтелосложен",
    ],
    "looksmaxxing": [
        r"\bкачалк", r"\bлуксмакс", r"looksmax", r"\bмьюинг\b", r"\bmewing", r"\bбарбершоп",
        r"\bимплант\b", r"хирург\w* (?:челюст|лиц)", r"уход за (?:кож|собой)", r"\bстилист",
    ],
    # Блок D. Идеология
    "blackpill_fatalism": [
        r"\bblackpill", r"\bблекпил", r"\bчёрная таблетк", r"генетическ\w* лотере", r"\bгенетик\w* решает",
        r"\bпредопредел", r"ничего не измен", r"\bобречён", r"родился (?:уродом|всратым|низким)",
    ],
    "lookism": [
        r"судят по внешности", r"внешность\w* решает", r"решает (?:лицо|внешност|рост|генетик)",
        r"\bлукизм", r"\blookism", r"всё решает внешн", r"мужчин\w* (?:оценива|судят) по внешн",
    ],
    "online_validation": [
        r"\bтред\b", r"\bна форуме", r"\bв треде\b", r"\bанон\b", r"\bпарашу?\b", r"таки[ей] же как (?:я|мы)",
        r"только (?:тут|здесь|на дваче) понима",
    ],
    "hypergamy_belief": [
        r"\bгипергам", r"бабы выбирают (?:по|топ|чед|альф)", r"женщин\w* (?:хотят|выбирают|нужн)\w*\s*(?:чед|альф|топ|богат|высок)",
        r"\bчед\b", r"\bchad\b", r"\bальфач", r"\bстейси\b", r"\bstacy", r"\b80/20\b", r"\bбета\b.{0,10}мужик",
        r"женщин\w* гипер",
    ],
    "violence_justification": [
        r"\bпонимаю (?:брейвик|роджер|стрелк)", r"\bElliot Rodger", r"\bроджер\w*\b.{0,20}(?:герой|прав|понима)",
        r"бабы (?:заслужил|сами виноват)", r"\bинцел-восстани", r"\bбета-апрайзинг", r"они (?:это )?заслужили",
    ],
}

# --- Теги субъективных причин (слой 2 кодбука) ---
CAUSE_MARKERS = {
    "appearance": FEATURE_MARKERS["physical_self_assessment"] + FEATURE_MARKERS["looksmaxxing"]
        + [r"\bвнешност", r"\bнекрасив", r"\bуродлив"],
    "money_status": FEATURE_MARKERS["material_status"],
    "social_skills": FEATURE_MARKERS["rejection_sensitivity"]
        + [r"не умею (?:общат|знаком|флирт)", r"\bпикап", r"\bнавык\w* общени", r"\bинициатив"],
    "bullying": FEATURE_MARKERS["bullying_history"],
    "mental_health": FEATURE_MARKERS["suicidality"] + FEATURE_MARKERS["autism_neuroticism"]
        + [r"\bдепресс", r"\bтревог"],
    "women_blame": FEATURE_MARKERS["hypergamy_belief"] + [r"\bбабы\b.{0,20}(?:винова|сами|такие)", r"рынок отношени"],
    "fatalism_blackpill": FEATURE_MARKERS["blackpill_fatalism"],
    "misogyny_aggression": FEATURE_MARKERS["violence_justification"]
        + [r"\bбабьё\b", r"\bшлюх", r"\bтёлки тупы", r"ненавижу баб"],
    "self_blame": FEATURE_MARKERS["self_blame"],
    "coping": FEATURE_MARKERS["looksmaxxing"]
        + [r"\bзабил\b", r"\bсмирился", r"\bуход в себя", r"\bруминац", r"\bсаморазвит", r"\bмгтоу\b", r"\bmgtow"],
}


def _compile(markers: dict) -> dict:
    return {k: [re.compile(p, re.IGNORECASE) for p in pats] for k, pats in markers.items()}


_FEATURE_RE = _compile(FEATURE_MARKERS)
_CAUSE_RE = _compile(CAUSE_MARKERS)


def detect_features(text: str) -> dict:
    """Бинарный вектор по 19 признакам реестра."""
    t = text or ""
    return {k: int(any(rx.search(t) for rx in pats)) for k, pats in _FEATURE_RE.items()}


def detect_causes(text: str) -> list:
    """Список сработавших тегов субъективных причин."""
    t = text or ""
    return [k for k, pats in _CAUSE_RE.items() if any(rx.search(t) for rx in pats)]


FEATURE_KEYS = list(FEATURE_MARKERS.keys())
CAUSE_KEYS = list(CAUSE_MARKERS.keys())
FEATURE_BLOCKS = {
    "A_деривация_идентичность": ["def_involuntary_celibate", "self_identification", "time_criterion", "need_intimacy"],
    "B_психология_здоровье": ["suicidality", "rejection_sensitivity", "social_isolation", "autism_neuroticism", "self_blame", "therapy_distrust"],
    "C_быт_внешность": ["bullying_history", "material_status", "physical_self_assessment", "looksmaxxing"],
    "D_идеология": ["blackpill_fatalism", "lookism", "online_validation", "hypergamy_belief", "violence_justification"],
}
