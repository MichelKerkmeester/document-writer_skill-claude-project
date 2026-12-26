"""Shared line model for documents in ClickUp markdown."""
import re

DIVIDER = '* * *'
CARD = re.compile(r'\[.*\]\(https://t\d+\.p\.clickup')
ENDS_WITH_QUOTE = re.compile(r'[”"’][¹²³⁴-⁹0-9]*$')
SPEAKER = re.compile(r"[A-Z][\w'’-]+(?: (?:[a-z]{2,4} )*[A-Z][\w'’-]+){0,2}")
JOB_TITLE = re.compile(r', (CEO|CFO|CMO|COO|[Cc]hief|[Pp]resident|VP|[Hh]ead|[Dd]irector|[Ff]ounder)')


def kind(line):
    """Name the block type of one line."""
    s = line.replace('\xa0', ' ').strip()
    if not s:
        return 'blank'
    if re.fullmatch(r'#+', s):
        return 'spacer'
    if re.match(r'#+ ', s):
        return 'heading'
    if s in ('* * *', '---', '***'):
        return 'divider'
    if s == '*' or re.match(r'[*-]\s+', s) or re.match(r'\d+\.\s', s):
        return 'item'
    if s.startswith('|'):
        return 'table'
    if s.startswith('>'):
        return 'quote'
    if CARD.match(s):
        return 'card'
    return 'text'


def level(line):
    """Heading level, 0 when the line is no heading."""
    return len(line) - len(line.lstrip('#')) if kind(line) in ('heading', 'spacer') else 0


def fence_mask(lines):
    """True for each line inside or on a code fence, which no layout rule may touch."""
    inside, mask = False, []
    for line in lines:
        fence = line.lstrip().startswith('```')
        mask.append(inside or fence)
        if fence:
            inside = not inside
    return mask


def is_label(line):
    """A bold-only line that titles the text under it, such as a name or a question, unlike a bold statement."""
    m = re.fullmatch(r'\*\*([^*]+)\*\*', line.strip())
    return bool(m and (m[1].startswith('Chart:') or (len(m[1]) <= 90 and m[1].endswith('?')) or (len(m[1]) <= 62 and not re.search(r'[.!]$', m[1]))))


def split_lead(line):
    """Give a bold title at the start of a paragraph its own line, or return None when there is none."""
    m = re.match(r'(\*\*[^*]+[.?]\*\*) +(\S.*)$', line)
    title = m and re.sub(r'\.\*\*$', '**', m[1])
    return [title, m[2]] if m and is_label(title) and '. ' not in title else None


def stays_together(a, b):
    """True when two touching text lines are one unit, such as a quote and its speaker."""
    a, b = a.strip(), b.strip()
    if is_label(b):
        return False
    if is_label(a) or b.startswith('— '):
        return True
    if ENDS_WITH_QUOTE.search(a) and len(b) < 110:
        if SPEAKER.fullmatch(b) or re.match(r'\*\*[A-Z][^*]+\*\*, ', b) or (JOB_TITLE.search(b) and not re.search(r'[.!?:”"]$', b)):
            return True
    if a.startswith('#') and b.startswith('#'):
        return True
    if len(a) <= 40 and a.endswith(':'):
        return True
    # Labels in other languages start with an accented capital or hold a comma or apostrophe.
    field = r"(\*\*)?[A-ZÀ-ÖØ-Þ][\w ,']{1,20}:(\*\*)? "
    return bool(re.match(field, a) and re.match(field, b) and max(len(a), len(b)) < 160) or 'mailto:' in b and len(b) < 120
