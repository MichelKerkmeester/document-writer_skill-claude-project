#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: LANGUAGE SWITCH
# ───────────────────────────────────────────────────────────────

"""Test oracle for the output language rule every writer shares.

The rule in words is the authority, and a model applies it by meaning. This
script is the checkable floor under it: it settles which language the result
gets and whether one question comes first, so a change to the rule cannot
quietly send an English request to another language's files.

Order: a language named for the output, then one question when the instruction
and the pasted text differ, then the language of the request, then English.

Every system that writes in more than one language keeps a byte-equal copy of
this script and its fixtures, because some of them are public repositories that
must run on their own.

One system differs on purpose. A document writer that formats or refines a page
keeps its language and asks nothing, so it runs the fixtures with --edits-keep.
A row with "kept" is such an edit, and "kept" is what that system expects.

Usage: python3 language_switch.py [--edits-keep] [fixtures.json]
Exit codes: 0 when every fixture passes, 1 when one fails, 2 on a bad file.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# ───────────────────────────────────────────────────────────────
# 1. WORD TABLES (ALL WITHOUT ACCENTS, BECAUSE PEOPLE TYPE WITHOUT THEM)
# ───────────────────────────────────────────────────────────────

LANGUAGES = ("en", "nl", "de", "fr", "es", "it", "pt")

# Every spelling staff use for a language, in all seven languages.
NAMES: Dict[str, str] = {
    "en": "english|engels|engelse|englisch|englische[nrsm]?|anglais|anglaise|ingles|inglesa|inglese",
    "nl": "dutch|flemish|nederlands|nederlandse|vlaams|vlaamse|niederlandisch|niederlandische[nrsm]?|"
          "hollandisch|neerlandais|neerlandaise|flamand|neerlandes|neerlandesa|holandes|holandesa|olandese",
    "de": "german|duits|duitse|deutsch|deutsche[nrsm]?|allemand|allemande|aleman|alemana|tedesco|tedesca|"
          "alemao|alema",
    "fr": "french|frans|franse|franzosisch|franzosische[nrsm]?|francais|francaise|frances|francesa|francese",
    "es": "spanish|spaans|spaanse|spanisch|spanische[nrsm]?|espagnol|espagnole|espanol|espanola|"
          "spagnolo|spagnola|espanhol|espanhola|castellano",
    "it": "italian|italiaans|italiaanse|italienisch|italienische[nrsm]?|italien|italienne|italiano|italiana",
    "pt": "portuguese|portugees|portugese|portugiesisch|portugiesische[nrsm]?|portugais|portugaise|"
          "portugues|portuguesa|portoghese",
}
# Languages people ask for that no writer covers.
OTHER_NAMES = (
    "polish|pools|polnisch|polonais|swedish|zweeds|schwedisch|danish|deens|danisch|norwegian|noors|"
    "finnish|fins|turkish|turks|turkisch|russian|russisch|ukrainian|chinese|chinees|japanese|japans|"
    "korean|koreaans|arabic|arabisch|arabe|greek|grieks|czech|tsjechisch|hungarian|hongaars|romanian|"
    "roemeens|catalan|catalaans|hebrew|hindi")
_LANG = "(?:european |europees |brazilian )?(?P<{0}>" + "|".join(NAMES.values()) + "|" + OTHER_NAMES + ")"

# What a request can ask a writer to make. "A French headline" names the output
# and "a French bakery" does not, and this list is the difference.
ARTIFACT = (
    r"(?:deals?|headlines?|titles?|titel|titels|kop|koppen|copy|texts?|tekst|teksten|text|texte|texto|testo|"
    r"captions?|posts?|e-?mails?|ads?|advertentie|anzeige|annonce|anuncio|annuncio|newsletters?|nieuwsbrief|"
    r"push|messages?|bericht|nachricht|message|mensaje|messaggio|mensagem|notifications?|banners?|slogans?|"
    r"taglines?|ctas?|buttons?|versions?|versie|fassung|version|versione|versao|variants?|variations?|"
    r"tickets?|tasks?|taak|taken|subtasks?|aufgabe|tache|tarea|bugs?|bug reports?|fehlerbericht|briefings?|"
    r"stor(?:y|ies)|epics?|prds?|docs?|documents?|document|dokument|documento|documentation|pages?|pagina|"
    r"seite|landing pages?|wikis?|playbooks?|guides?|handleiding|leitfaden|guia|guida|summar(?:y|ies)|"
    r"samenvatting|zusammenfassung|resume|resumen|resumo|riassunto|updates?|dictionar(?:y|ies)|glossary|"
    r"woordenlijst|runbooks?|proposals?|voorstel|angebot|titre|titolo|titulo|onboarding|scripts?|descriptions?)")

CREATE = (
    r"(?:write|make|create|draft|give|generate|need|want|prepare|build|do|"
    r"schrijf|maak|geef|wil|bouw|stel|"
    r"schreib|schreibe|erstelle|erstell|mach|gib|brauche|verfasse|"
    r"ecris|redige|cree|fais|donne|faites|creez|"
    r"escribe|redacta|crea|haz|dame|necesito|"
    r"scrivi|fai|dammi|prepara|"
    r"escreve|cria|faz|preciso|da-me)")

NEGATION = (
    r"(?:not|no|never|without|n't|instead of|rather than|niet|geen|nooit|in plaats van|"
    r"nicht|kein\w*|statt|anstatt|pas|sans|au lieu de|sin|en vez de|non|senza|invece di|invece che|"
    r"nao|sem|em vez de)")

# A verb that says something already is in a language. In a bug or a ticket that
# is the subject of the work and never a wish about the ticket itself.
STATE = (
    r"(?:shows?|shown|showing|displays?|displayed|appears?|appeared|is|are|was|were|stays?|stayed|remains?|"
    r"comes?|came|arrives?|receives?|received|gets?|got|sends?|sent|renders?|switches|falls back|speaks?|"
    r"toont|tonen|staat|staan|blijft|blijven|komt|komen|verschijnt|verschijnen|krijgt|krijgen|"
    r"steht|stehen|bleibt|erscheint|kommt|zeigt|zeigen|"
    r"affiche|affichent|reste|apparait|est|sont|"
    r"aparece|aparecen|muestra|sale|esta|estan|"
    r"mostra|appare|resta|"
    r"mostram|fica)")

TRANSLATE = (r"(?:translat\w+|localis\w+|localiz\w+|vertaal\w*|vertal\w+|ubersetz\w*|tradui\w*|traduz\w*|"
             r"traduc\w*|tradur\w*|support\w*|ondersteun\w*|switch\w*|"
             r"add(?:s|ing)?(?=\s+(?:" + "|".join(NAMES.values()) + r")\b))")

# Words that may follow "in German" when the phrase is about the output. A noun
# there makes it something else, as in "in German supermarkets".
AFTER = (
    r"(?=\s*(?:$|[.,;:!?)\]\n&/+]|-\s)|\s+(?:and|or|but|please|for|with|about|from|to|on|at|as|of|by|using|only|"
    r"too|instead|not|this|that|the|our|now|then|so|because|when|where|who|which|based|asking|saying|telling|"
    r"en|of|maar|voor|met|over|van|aub|alstublieft|graag|als|op|aan|die|dat|niet|"
    r"und|oder|aber|fur|mit|uber|bitte|von|zu|nicht|"
    r"et|ou|mais|pour|avec|sur|de|du|des|pas|"
    r"y|o|pero|para|con|sobre|por|no|"
    r"e|ma|per|su|di|non|"
    r"mas|com|sobre|nao)\b)")

# Function words and the verbs a request opens with. A verb that belongs to one
# language alone counts double, so a short request is still read right. Words
# that names and English briefs carry, such as le, la, il, de and per, stay out.
MARKERS: Dict[str, str] = {
    "en": "the and for with our this you your an of a to from is are it that these about more less it's i my we "
          "please need want how what when who first shorter longer into on by at new",
    "nl": "het een voor met niet eigen jouw onze maar dezelfde ontvangt weggeven deze wij maken posten ik wil "
          "graag dit naar over kunnen kun jij je van bij ook nog er zijn wordt waar hoe wat hier geen alleen "
          "korter langer beter hem snelle uit om als dat op te en of",
    "de": "der das und fur nicht ist wir erhaltst dein unser eine mit bei auf ein einen einem nach von dem zum "
          "zur im ich bitte diesen dieses diese uber auch noch kurzer unsere unseren sich wird den "
          "du dich deine deinen bekommst bekommt",
    "fr": "les une un avec pour nous tu notre votre nos ta tes dans chez sur au aux recois valeur offert offerte "
          "est cette ce plus je veux et des du que qui",
    "es": "un una para con tu tus su nos este esta nuestro nuestra nuestros nuestras recibes tambien valor "
          "oferta enviado enviados por los las del que y quiero mas en el "
          "llega llegan enviamos hacemos puerta dias",
    "it": "un una uno con tu gli che nel nostro nostra nostri nostre tuo tua ricevi anche questo questa valore "
          "offerta spedito spediti spedita per della del piu voglio sono e "
          "arriva arrivano spediamo facciamo giorni",
    "pt": "um uma para tu teu tua nos ao este esta nosso nossa nossos nossas recebes tambem nao valor oferta "
          "enviado enviados por os as do dos mais quero que e "
          "chega chegam enviamos fazemos porta dias",
}
VERBS: Dict[str, str] = {
    "en": "write make create improve fix check shorten rewrite turn give draft format clean score translate "
          "review summarize summarise update generate prepare change",
    "nl": "maak schrijf verbeter controleer herschrijf vertaal geef zet verkort corrigeer",
    "de": "schreib schreibe erstelle erstell verbessere prufe kurze ubersetze mach formatiere korrigiere",
    "fr": "ecris redige cree creez creer fais ameliore verifie raccourcis traduis corrige",
    "es": "escribe redacta haz mejora revisa acorta traduce corrige",
    "it": "scrivi fai migliora controlla accorcia traduci correggi",
    "pt": "escreve cria faz melhora verifica encurta traduz corrige",
}

# What follows a language that opens the clause, as in "In German write a headline"
# or "In het Duits wil ik een titel". Anywhere else a verb there says nothing.
OPENS = r"(?:^|(?<=[.,;:!?\n(])|(?<=\bbut)|(?<=\bmaar)|(?<=\baber)|(?<=\bmais))\s*(?:please\s+)?"
ASKS = (
    r"(?=\s+(?:please\s+|bitte\s+|graag\s+)?(?:(?:i|we|ik|ich|wir|je|j'|can|could|would|kun|kan|wil|kannst|konntest|"
    r"peux|pourrais|puedes|puoi|podes)\s+(?:(?:you|je|jij|du|tu|ik|like|a)\s+)?(?:please\s+)?)?"
    r"(?:" + "|".join(sorted({verb for words in VERBS.values() for verb in words.split()})) + r"|" + CREATE + r")\b)")

# Words between two named languages that take the first one back.
CORRECTS = (r"\b(?:no|nope|sorry|actually|rather|instead|wait|i mean|scrap|nee|toch|liever|nein|doch|lieber|"
            r"non|plutot|mejor|perdon|anzi|meglio|nao|alias|melhor)\b")
AND = r"(?:\b(?:and|plus|en|und|et|y|e|as well as)\b|[&+])"

JOIN = r"(?:\s*,\s*|\s*/\s*|\s*&\s*|\s*\+\s*|\s+(?:and|plus|en|und|et|y|e|as well as|and also)\s+)"

_MARKER_SETS = {lang: set(words.split()) for lang, words in MARKERS.items()}
_VERB_SETS = {lang: set(words.split()) for lang, words in VERBS.items()}

# ───────────────────────────────────────────────────────────────
# 2. READING THE TEXT
# ───────────────────────────────────────────────────────────────


def plain(text: str) -> str:
    """Fold accents and curly apostrophes, keeping case and every position."""
    out = []
    for char in text.replace("’", "'").replace("ß", "s"):
        base = unicodedata.normalize("NFD", char)[0]
        out.append(base if len(base) == 1 else char)
    return "".join(out)


_URL = re.compile(r"(?:https?://|www\.)\S+|\b[\w.-]+\.(?:com|nl|be|de|at|ch|fr|es|it|pt|eu|uk|io|shop|store|net|org)\b\S*",
                  re.IGNORECASE)
_QUOTED = re.compile(r"\"[^\"\n]*\"|“[^”\n]*”|„[^“”\n]*[“”]|«[^»\n]*»|`[^`\n]*`|(?<!\w)'[^'\n]{2,}'(?!\w)")
_NAME_RUN = re.compile(r"\b[A-Z][\w'&-]*(?:\s+(?:[A-Z][\w'&-]*|da|de|della|del|di|et|e|y|en|van|von|du|au|&))*\s+[A-Z][\w'&-]*")


def text_language(text: str, least: int = 2) -> Optional[str]:
    """The one language the function words point to, or None when they do not decide."""
    cleaned = _QUOTED.sub(" ", _URL.sub(" ", plain(text)))
    cleaned = _NAME_RUN.sub(" ", cleaned)
    words = re.findall(r"[a-z]+(?:'[a-z]+)?", cleaned.lower())
    seen = set(words)
    counts = {lang: len(seen & _MARKER_SETS[lang]) + 2 * len(seen & _VERB_SETS[lang]) for lang in LANGUAGES}
    ranked = sorted(counts.values(), reverse=True)
    best = max(counts, key=lambda lang: counts[lang])
    if counts[best] < least or ranked[0] == ranked[1]:
        return None
    return best


# A word that points at the text under it, such as "improve this" or "maak dit korter".
_POINTS = re.compile(r"\b(?:this|these|it|following|dit|deze|dies|diese[nrsm]?|das|folgende[nrsm]?|ceci|cela|ca|cette|"
                     r"suivante?|esto|este|esta|siguiente|questo|questa|seguente|isto|seguinte)\b", re.IGNORECASE)


def full_sentence(head: str, tail: str) -> bool:
    """True when a short text under an instruction is a sentence, not a label, a title or a product name."""
    if len(re.findall(r"[^\W\d]+", tail)) < 4:
        return False
    return bool(re.search(r"[.!?][\"'”’»)]*\s*$", tail) or _POINTS.search(plain(head)))


def split_request(text: str) -> Tuple[str, str]:
    """The instruction and the pasted text, when a colon or a line break parts them."""
    breaks = [hit for hit in re.finditer(r"\n+|:\s", text)]
    for hit in breaks:
        head, tail = text[:hit.start()], text[hit.end():]
        other = text_language(tail)
        if not head.strip() or not other:
            continue
        differs = other != text_language(head, 1)
        if len(re.findall(r"\w+", tail)) >= 8 and (differs or hit.group(0).startswith("\n")):
            return head, tail
        if differs and full_sentence(head, tail):
            return head, tail
    return text, ""


# ───────────────────────────────────────────────────────────────
# 3. NAMED LANGUAGES
# ───────────────────────────────────────────────────────────────

def _code(word: str) -> str:
    for lang, names in NAMES.items():
        if re.fullmatch(names, word):
            return lang
    return "other"


_NAMING = [
    # "in German", "auf Deutsch", "en français", "in het Duits"
    re.compile(r"\b(?:in|in het|in het gewoon|into|to|auf|ins|en|em|al|naar|naar het)\s+(?:simple |plain |clear |both )?"
               + _LANG.format("a") + r"\b" + AFTER),
    # "In German write a headline", "Auf Deutsch schreib einen Titel"
    re.compile(OPENS + r"(?:in|in het|auf|en|em)\s+" + _LANG.format("a") + r"\b" + ASKS),
    # "make it Dutch", "maak hem Nederlands", "keep this in English"
    re.compile(r"\b(?:make|turn|keep|maak|hou|zet|mach|rends|hazlo|fallo|torna)\s+(?:it|this|that|them|hem|het|dit|deze|es|"
               r"das|le|la)?\s*" + _LANG.format("a") + r"\b" + AFTER),
    # "language: German", "taal: Duits"
    re.compile(r"\b(?:language|taal|sprache|langue|idioma|lingua)\s*[:=]\s*" + _LANG.format("a") + r"\b"),
]
_BARE = re.compile(r"\s*(?:(?:the|het|das|le|el|in|please)\s+)*" + _LANG.format("a")
                   + r"(?:\s+(?:please|one|aub|graag|bitte|version|versie))?\s*[.!]?\s*")
_DET = r"(?:an?|one|two|three|four|five|\d+|een|ein|eine|einen|une?|una|uno|uma?|some|more)"
_ADJECTIVE = re.compile(r"\b" + _DET + r"\s+(?:\w+\s+){0,2}?" + _LANG.format("a") + r"\s+(?:[\w-]+\s+){0,2}?" + ARTIFACT + r"\b")
_POSTPOSED = re.compile(r"\b" + _DET + r"\s+(?:\w+\s+){0,1}?" + ARTIFACT + r"\s+" + _LANG.format("a") + r"\b")
_BARE_ADJECTIVE = re.compile(r"\b" + CREATE + r"\s+(?:me\s+|us\s+|mij\s+)?" + _LANG.format("a") + r"\s+" + ARTIFACT + r"\b")
_UNCLEAR = re.compile(r"\b" + CREATE + r"\s+(?:me\s+|mij\s+)?(?:the|our|de|het|onze|der|die|das|l[ea])\s+"
                      + _LANG.format("a") + r"\s+" + ARTIFACT + r"\b")
_CHAT = re.compile(r"\b(?:answer|reply|respond|talk|explain|antwoord|antworte|reponds|responde|rispondi)\w*"
                   r"(?:\s+(?:to\s+)?(?:me|us|mij|ons|mir|moi|allways|always))*\s+(?:in|in het|auf|en|em)\s+" + _LANG.format("a") + r"\b")
_SUBJECT_TRANSLATE = re.compile(
    r"\b" + ARTIFACT + r"\b[^.;\n]*?\b" + TRANSLATE + r"\b[^.,;\n]*")
_CHAIN = re.compile(JOIN + r"(?:(?:in|in het|auf|en|em)\s+)?" + _LANG.format("a") + r"\b(?!\s+(?:market|markt|customers|klanten))")


def _negated(lowered: str, start: int) -> bool:
    clause = re.split(r"[.,;:!?\n]|\bbut\b|\bmaar\b|\baber\b|\bmais\b|\bpero\b|\bma\b|\bmas\b", lowered[:start])[-1]
    window = " ".join(clause.split()[-4:])
    return bool(re.search(r"(?:^|\s|(?<=n't))" + NEGATION + r"(?:\s|$)|n't\b", " " + window + " "))


def _states(lowered: str, start: int) -> bool:
    """True when the clause says something already is in that language."""
    clause = re.split(r"[.,;:!?\n]", lowered[:start])[-1]
    hits = list(re.finditer(r"\b" + STATE + r"\b", clause))
    if not hits:
        return False
    return not re.search(r"\b" + CREATE + r"\b", clause[hits[-1].end():])


def _wanted(lowered: str, groups: List[Tuple[int, int, List[str]]]) -> List[str]:
    """The last named languages, plus the ones before them that "and" joins.

    "A French version and a German version" asks for both. "In German, no, in
    French" takes the first one back, and so does a new sentence.
    """
    wanted, joined = list(groups[-1][2]), False
    for before, after in zip(reversed(groups[:-1]), reversed(groups[1:])):
        between = lowered[before[1]:after[0]]
        if re.search(r"[.;!?\n]", between) or re.search(CORRECTS, between):
            break
        if re.search(AND, between):
            joined = True
        elif not (joined and "," in between):
            break
        wanted = before[2] + wanted
    return list(dict.fromkeys(wanted))


def named_languages(instruction: str) -> Tuple[List[str], bool]:
    """The languages named for the output, and whether a phrase can mean both things."""
    lowered = _QUOTED.sub(lambda hit: " " * len(hit.group(0)), _URL.sub(lambda hit: " " * len(hit.group(0)), plain(instruction))).lower()
    answer = _BARE.fullmatch(lowered)
    if answer:
        return [_code(answer.group("a"))], False
    blank = lambda hit: " " * len(hit.group(0))  # noqa: E731
    lowered = _CHAT.sub(blank, lowered)
    subject = _SUBJECT_TRANSLATE.search(lowered)
    if subject:
        verb = list(re.finditer(r"\b" + TRANSLATE + r"\b", subject.group(0)))[0]
        lowered = lowered[:subject.start() + verb.start()] + " " * (subject.end() - subject.start() - verb.start()) + lowered[subject.end():]
    hits: List[Tuple[int, int, int, str]] = []
    for pattern in _NAMING:
        for hit in pattern.finditer(lowered):
            if not _negated(lowered, hit.start()) and not _states(lowered, hit.start()):
                hits.append((hit.start("a"), hit.end("a"), hit.start(), _code(hit.group("a"))))
    for pattern in (_ADJECTIVE, _POSTPOSED, _BARE_ADJECTIVE):
        for hit in pattern.finditer(lowered):
            clause = re.split(r"[.,;:!?\n]|\band\b|\ben\b|\bund\b|\bet\b", lowered[:hit.start()])[-1]
            if re.search(r"\b" + ARTIFACT + r"\b", clause) or _negated(lowered, hit.start("a")) or _states(lowered, hit.start()):
                continue  # "a ticket for a French landing page" is about that page
            hits.append((hit.start("a"), hit.end("a"), hit.start(), _code(hit.group("a"))))
    if not hits:
        unclear = _UNCLEAR.search(lowered)
        return [], bool(unclear)
    groups: List[Tuple[int, int, List[str]]] = []
    for start, end, opens, code in sorted(set(hits)):
        if groups and start < groups[-1][1]:
            continue
        group = [code]
        while True:
            more = _CHAIN.match(lowered, end)
            if not more:
                break
            group.append(_code(more.group("a")))
            end = more.end("a")
        groups.append((opens, end, group))
    return _wanted(lowered, groups), False


# ───────────────────────────────────────────────────────────────
# 4. THE RULE
# ───────────────────────────────────────────────────────────────

def resolve(text: str, pasted: str = "", current: str = "", writes: bool = True,
            keeps: bool = False) -> Dict[str, Any]:
    """Settle the output language of one request.

    `pasted` is text the user attached or pasted, when the caller knows it.
    `current` is the language of the work a follow-up changes. `writes` is False
    for a request that only scores or checks a text. `keeps` is True for an edit
    in a system whose edits keep the language of the document and ask nothing.
    """
    instruction, source = (text, pasted) if pasted else split_request(text)
    named, unclear = named_languages(instruction)
    if "other" in named:
        return {"languages": [], "ask": True, "reason": "unsupported"}
    if named:
        return {"languages": named, "ask": False, "reason": "named"}
    if unclear:
        return {"languages": [], "ask": True, "reason": "unclear"}
    if current:
        return {"languages": [current], "ask": False, "reason": "follow-up"}
    own = text_language(instruction, 2 if not source else 1)
    if source and writes:
        other = text_language(source)
        if keeps and other:
            return {"languages": [other], "ask": False, "reason": "kept"}
        if own is None and other:
            return {"languages": [other], "ask": False, "reason": "request"}
        if other and other != own:
            return {"languages": [], "ask": True, "reason": "differs"}
    if own:
        return {"languages": [own], "ask": False, "reason": "request"}
    return {"languages": ["en"], "ask": False, "reason": "default"}


def output_language(text: str) -> str:
    """The one language whose files a request opens. An open question opens none, so it reads as English."""
    settled = resolve(text)
    return settled["languages"][0] if settled["languages"] else "en"


# ───────────────────────────────────────────────────────────────
# 5. FIXTURE RUNNER
# ───────────────────────────────────────────────────────────────

def run_fixtures(path: Path, edits_keep: bool = False) -> Tuple[int, List[str]]:
    """Return how many fixtures ran and one line per failure."""
    fixtures = json.loads(path.read_text(encoding="utf-8"))["fixtures"]
    failures = []
    for row in fixtures:
        kept = edits_keep and "kept" in row
        expect, reason = (row["kept"], "kept") if kept else (row["expect"], row.get("reason"))
        got = resolve(row["input"], row.get("pasted", ""), row.get("current", ""), row.get("writes", True), kept)
        actual = "ask" if got["ask"] else "+".join(got["languages"])
        if actual != expect or (reason and reason != got["reason"]):
            failures.append(f"{row['input'][:90]!r}: expected {expect}, got {actual} ({got['reason']})")
    return len(fixtures), failures


def main(argv: List[str]) -> int:
    edits_keep = "--edits-keep" in argv
    names = [word for word in argv[1:] if word != "--edits-keep"]
    path = Path(names[0]) if names else Path(__file__).resolve().parent / "fixtures.json"
    try:
        total, failures = run_fixtures(path, edits_keep)
    except (OSError, ValueError, KeyError) as error:
        print(f"cannot read {path}: {error}", file=sys.stderr)
        return 2
    for line in failures:
        print("FAIL " + line)
    print(f"language switch: {total - len(failures)} of {total} pass")
    return 1 if failures or not total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
