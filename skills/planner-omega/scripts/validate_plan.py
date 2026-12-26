import argparse
import re
import sys
from pathlib import Path


def strip_code_spans(line):
    out = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] == '`':
            j = i
            while j < n and line[j] == '`':
                j += 1
            ticks = j - i
            k = j
            closed = -1
            while k < n:
                if line[k] == '`':
                    m = k
                    while m < n and line[m] == '`':
                        m += 1
                    if m - k == ticks:
                        closed = m
                        break
                    k = m
                else:
                    k += 1
            if closed != -1:
                i = closed
                continue
            out.append(line[i:j])
            i = j
        else:
            out.append(line[i])
            i += 1
    return ''.join(out)


def heading_slug(raw):
    text = re.sub(r'!?\[([^\]]*)\]\([^)]*\)', r'\1', raw)
    text = re.sub(r'!?\[([^\]]*)\]\[[^\]]*\]', r'\1', text)
    text = re.sub(r'(?<!\w)_+|_+(?!\w)', '', text)
    text = re.sub(r'[`*~]', '', text)
    text = re.sub(r'[^\w\s-]', '', text.lower())
    text = re.sub(r'\t+', ' ', text).strip()
    return text.replace(' ', '-')


def is_status_tag(marker):
    return (
        len(marker) >= 2
        and bool(re.fullmatch(r'[A-Z0-9][A-Z0-9 _/-]+', marker))
        and any(c.isalpha() for c in marker)
        and not re.fullmatch(r'[X\s]+', marker)
    )


def validate(text):
    errors = []
    warnings = []
    slugs = set()
    links = []
    fence = None
    tasks = 0
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if marker:
            token, suffix = marker.groups()
            if fence is None:
                if token[0] == '`' and '`' in suffix:
                    pass
                else:
                    fence = (token[0], len(token), number)
                    continue
            else:
                if token[0] == fence[0] and len(token) >= fence[1] and not suffix.strip():
                    fence = None
                continue
        if fence:
            continue
        heading = re.match(r'^ {0,3}#{1,6}[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$', line)
        if heading:
            base = heading_slug(heading.group(1))
            slug = base
            suffix = 0
            while slug in slugs:
                suffix += 1
                slug = f'{base}-{suffix}'
            slugs.add(slug)
        cleaned = strip_code_spans(line)
        links.extend(
            (number, link)
            for link in re.findall(r'(?<!!)\[[^\]]+\]\(#([^)\s]+)(?:\s+[^)]*)?\)', cleaned)
        )
        task = re.match(r'^\s*(?:[-*+]|\d+[.)])\s+\[([^\]]*)\](?:\s+|$)', line)
        if task:
            mark = task.group(1)
            if not is_status_tag(mark):
                if mark not in (' ', 'x', 'X'):
                    errors.append(f'L{number}: invalid checkbox marker')
                tasks += 1
    if fence:
        errors.append(f'L{fence[2]}: unclosed code fence')
    for number, link in links:
        if link not in slugs:
            errors.append(f'L{number}: missing heading link #{link}')
    if not slugs:
        warnings.append('No headings found')
    if not tasks:
        warnings.append('No actionable checkboxes found')
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description='Check Markdown plan structure')
    parser.add_argument('plan', type=Path)
    args = parser.parse_args()
    try:
        text = args.plan.read_text(encoding='utf-8-sig')
    except OSError as error:
        parser.error(str(error))
    errors, warnings = validate(text)
    for message in errors:
        print(f'ERROR: {message}')
    for message in warnings:
        print(f'WARN: {message}')
    if not errors and not warnings:
        print('PASS: Markdown structure checked; content and feasibility not verified')
    return int(bool(errors))


if __name__ == '__main__':
    sys.exit(main())
