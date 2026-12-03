import json
OUT = r'C:\Users\SCL\AppData\Local\Temp\claude\957de15588b1c4e4\dc0d8377-1b63-4e58-90a9-61cc4a396d19\scratchpad\hist\raw\brk_05.jsonl'

def add(page, ch, items):
    with open(OUT, 'a', encoding='utf-8') as f:
        for n, tags, stem, opts, ans in items:
            f.write(json.dumps(dict(src='brk', ref=f'{ch}-{n}', page=page, tags=tags, lang='kn',
                                    stem=stem.strip(), opts=opts, ans=ans, expl=''), ensure_ascii=False) + '\n')
    print('added', page, len(items))
