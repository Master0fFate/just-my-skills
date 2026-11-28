import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def validate(text):
    errors = []
    warnings = []
    headings = Counter()
    links = []
    fence = None
    tasks = 0
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r'^\s*(`{3,}|~{3,})(.*)$', line)
        if marker:
            token, suffix = marker.groups()
            if fence is None:
                fence = (token[0], len(token), number)
            elif token[0] == fence[0] and len(token) >= fence[1] and not suffix.strip():
                fence = None
            continue
        if fence:
            continue
        heading = re.match(r'^#{1,6}\s+(.+?)\s*#*\s*$', line)
        if heading:
            title = re.sub(r'[^\w\s-]', '', heading.group(1).lower())
            slug = re.sub(r'\s+', '-', title.strip())
            count = headings[slug]
            headings[slug] += 1
            if count:
                headings[f'{slug}-{count}'] += 1
        links.extend((number, link) for link in re.findall(r'(?<!!)\[[^]]+\]\(#([^)]+)\)', line))
        task = re.match(r'^\s*[-*+]\s+\[([^]]*)\]', line)
        if task:
            if task.group(1) not in (' ', 'x', 'X'):
                errors.append(f'L{number}: invalid checkbox marker')
            tasks += 1
    if fence:
        errors.append(f'L{fence[2]}: unclosed code fence')
    for number, link in links:
        if link not in headings:
            errors.append(f'L{number}: missing heading link #{link}')
    if not headings:
        warnings.append('No headings found')
    if not tasks:
        warnings.append('No actionable checkboxes found')
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description='Check Markdown plan structure')
    parser.add_argument('plan', type=Path)
    args = parser.parse_args()
    try:
        text = args.plan.read_text(encoding='utf-8')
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
