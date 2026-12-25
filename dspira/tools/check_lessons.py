#!/usr/bin/env python3
"""Check the file name, topic and number of every lesson.

    python3 tools/check_lessons.py               # a fraction of a second
    python3 tools/check_lessons.py --self-test

Jekyll reports none of these mistakes. It leaves out a lesson whose file name
is wrong or whose date is in the future, and when two lessons have the same
address, one replaces the other. The address is the file name without the date.
When a setting is there twice, only the last one counts.
"""
import collections
import datetime
import glob
import re
import sys

NAME = r'(\d{4}-\d{2}-\d{2})-[a-z0-9]+(-[a-z0-9]+)*\.md'


def problems(lessons, topics, today):
    """Say what is wrong. `lessons` maps a file name in _posts to its text."""
    numbers, addresses = collections.defaultdict(list), collections.defaultdict(list)
    for name, text in sorted(lessons.items()):
        parts = re.split(r'^---[ \t]*$', text.lstrip('\ufeff'), maxsplit=2, flags=re.M)
        if len(parts) < 3 or parts[0].strip():
            yield f'{name}: the settings between two lines of --- are missing at the top. Start from the lesson template.'
            continue

        def setting(key):
            found = re.search(rf'^{key}:[ \t]*(.*?)[ \t]*$', parts[1], re.M)
            return found[1] if found else ''

        keys = collections.Counter(re.findall(r'^(\w+):', parts[1], re.M))
        for key in sorted(key for key, times in keys.items() if times > 1):
            yield f'{name}: {key}: is there twice, and only the last one counts. Put everything in one line.'
        good = re.fullmatch(NAME, name)
        if not good:
            yield f'{name}: name the file YYYY-MM-DD-short-name.md, in lowercase with hyphens and no spaces.'
        for date in filter(None, [good and good[1], setting('date')[:10]]):
            try:
                if datetime.date.fromisoformat(date) > today:
                    yield f'{name}: {date} is in the future, so the lesson would stay hidden until then. Use today\'s date.'
            except ValueError:
                yield f'{name}: {date} is not a date.'
        topic = re.findall(r"""'([^']+)'|"([^"]+)"|([^\s\[\],'"][^\[\],'"]*)""", setting('categories'))
        topic = [''.join(t).strip() for t in topic]
        if len(topic) != 1 or topic[0] not in topics:
            yield f'{name}: categories must hold one of these topics: {", ".join(topics)}.'
        elif not re.fullmatch(r'\d+', setting('order')):
            yield f'{name}: order must be a whole number. It places the lesson within {topic[0]}.'
        else:
            numbers[topic[0], int(setting('order'))].append(name)
        if not setting('title').strip('\'"'):
            yield f'{name}: the title is missing. Add a line title: "Your title" at the top.'
        if setting('permalink'):
            yield f'{name}: remove the permalink line. The file name without the date is the address of the lesson.'
        elif good:
            addresses[name[11:-3]].append(name)
    for (topic, number), names in sorted(numbers.items()):
        if len(names) > 1:
            yield f'{" and ".join(names)} are both number {number} in {topic}. Change the order of the newer one; gaps are fine.'
    for address, names in sorted(addresses.items()):
        if len(names) > 1:
            yield f'{" and ".join(names)} have the same address, /{address}/. Rename the newer one.'


def self_test():
    topics, today = ['Observing', 'Astronomy'], datetime.date(2026, 12, 23)

    def lesson(order=1, topic="['Observing']", more=''):
        return f'---\ntitle: "A"\ncategories: {topic}\norder: {order}\n{more}---\nText\n'
    fine = {'2026-12-23-a.md': lesson(), '2020-01-01-b.md': lesson(8),
            '2020-01-01-c.md': lesson(8, 'Astronomy')}
    assert list(problems(fine, topics, today)) == []
    for name, text, expected in (
            ('2020-01-01 b.md', lesson(2), 'name the file'),
            ('b.md', lesson(2), 'name the file'),
            ('2026-12-24-b.md', lesson(2), 'in the future'),
            ('2020-13-01-b.md', lesson(2), 'not a date'),
            ('2020-01-01-b.md', lesson(2, more='date: 2027-01-01 10:00\n'), 'in the future'),
            ('2020-01-01-b.md', lesson(2, "['Observing', 'Astronomy']"), 'one of these topics'),
            ('2020-01-01-b.md', lesson(2, "['Astronomie']"), 'one of these topics'),
            ('2020-01-01-b.md', lesson(''), 'whole number'),
            ('2020-01-01-b.md', lesson(1), 'both number 1 in Observing'),
            ('2020-01-01-a.md', lesson(2), 'the same address'),
            ('2020-01-01-b.md', lesson(2).replace('title: "A"\n', ''), 'the title is missing'),
            ('2020-01-01-b.md', lesson(2, more='permalink: /b\n'), 'remove the permalink'),
            ('2020-01-01-b.md', lesson(2, more='redirect_from: /b\nredirect_from: /c\n'), 'there twice'),
            ('2020-01-01-b.md', 'Text only\n', 'settings between')):
        found = list(problems({'2026-12-23-a.md': lesson(), name: text}, topics, today))
        assert len(found) == 1 and expected in found[0], (name, expected, found)
    print('check_lessons.py finds each mistake it should.')


def main():
    if sys.argv[1:] == ['--self-test']:
        return self_test()
    with open('_data/modules.yml', encoding='utf-8') as file:
        topics = [line.split(':', 1)[1].strip().strip('\'"') for line in file if line.startswith('- category:')]
    lessons = {}
    for path in glob.glob('_posts/**/*', recursive=True):
        if re.search(r'\.\w+$', path):
            with open(path, encoding='utf-8') as file:
                lessons[path.split('/', 1)[1]] = file.read()
    found = list(problems(lessons, topics, datetime.date.today()))
    for problem in found:
        print('::error::' + problem)
    print(f'{len(lessons)} lessons, {len(found)} problems')
    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
