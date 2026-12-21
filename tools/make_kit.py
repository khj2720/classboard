#!/usr/bin/env python3
"""AI에게 줄 파일 두 가지를 만든다(규칙이 바뀌면 다시 돌린다).

  python3 tools/make_kit.py
    → guide/AI-KIT.md                  어떤 AI에든 자료와 함께 주는 한 파일(규칙 + 예시 + 할 일)
    → skills/classboard-lesson.zip     Claude 웹·앱(claude.ai)에 올리는 스킬

원본: guide/AUTHORING.md, guide/example.html, skills/classboard-lesson/SKILL.md
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUIDE = ROOT / 'guide'
SKILL = ROOT / 'skills' / 'classboard-lesson'
RAW = 'https://raw.githubusercontent.com/khj2720/classboard/main/guide/AI-KIT.md'

HEAD = f"""# classboard AI 키트 — 전자칠판 수업 HTML 만들기

<!-- 이 파일은 tools/make_kit.py가 guide/AUTHORING.md와 guide/example.html로 만든다. 직접 고치지 말고 원본을 고친 뒤 다시 만든다. -->

> **사람에게**: 이 파일(또는 주소 {RAW})과 수업 자료(PPT·PDF·HWPX·캡처)를 AI에게 주고
> 「AI-KIT 규칙대로 이 자료를 수업 HTML로 만들어 줘」라고 하면 된다.
> 캡처만 붙인 PPT는 PDF로 저장해서 주면 더 정확하다.

## 0. AI에게: 할 일

1. 아래 「작성 규칙」과 「완성 예시」를 끝까지 읽는다.
2. 받은 자료를 쪽마다 모두 본다. 캡처 그림 속 글·수식도 직접 읽어 옮긴다.
3. 규칙의 뼈대로 **수업 원본 HTML 한 파일**을 쓴다. 엔진 코드·`<script>`는 쓰지 않는다(엔진은 CDN 두 줄로 불러온다).
4. 그래프·도형만 그림으로 남긴다: `src="media/<수업 이름>/<파일>"`. 그림 파일을 만들 수 있으면 같이 내주고, 아니면 어느 장 어느 그림인지 목록을 적는다.
5. 완성한 HTML을 파일 하나(`<수업 이름>.html`)로 내준다. 파일을 못 만들면 코드 블록 하나에 전체를 담는다.
6. 짧게 알린다: 장 수, 그림으로 남긴 곳, 읽기 어려워 확신이 없는 곳.
7. 원본에 없는 답·해설은 지어내지 않는다. 원본에 답이 있으면 `.blank`·`.step`으로 숨긴다.

내주기 전 점검: 원본의 모든 쪽이 들어갔는가 · `$` 짝과 `&lt;` `&gt;` `&amp;` · 장 `id`가 겹치지 않는가 · 한 장이 1280×720을 넘치지 않을 만큼인가.

---

## 작성 규칙
"""


def kit_text():
    rules = (GUIDE / 'AUTHORING.md').read_text(encoding='utf-8')
    rules = rules.split('\n', 1)[1].lstrip('\n')          # 맨 위 제목 줄은 뺀다
    rules = re.sub(r'^## ', '### ', rules, flags=re.M)    # 한 단계 낮춘다
    example = (GUIDE / 'example.html').read_text(encoding='utf-8').rstrip('\n')
    return (HEAD + '\n' + rules.rstrip('\n') + '\n\n---\n\n## 완성 예시 (파일 전체)\n\n'
            '아래 파일을 그대로 열면 장 3개짜리 수업이 된다. 이 모양을 따른다.\n\n'
            '```html\n' + example + '\n```\n')


def write_zip(path):
    files = [
        ('classboard-lesson/SKILL.md', SKILL / 'SKILL.md'),
        ('classboard-lesson/references/AUTHORING.md', GUIDE / 'AUTHORING.md'),
        ('classboard-lesson/references/example.html', GUIDE / 'example.html'),
    ]
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, src in files:
            info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))   # 날짜를 고정해 git 변경을 줄인다
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, src.read_bytes())


def main():
    kit = GUIDE / 'AI-KIT.md'
    kit.write_text(kit_text(), encoding='utf-8')
    zp = ROOT / 'skills' / 'classboard-lesson.zip'
    write_zip(zp)
    for p in (kit, zp):
        print(f'만듦: {p.relative_to(ROOT)} ({p.stat().st_size / 1024:.1f} KB)')


if __name__ == '__main__':
    main()
