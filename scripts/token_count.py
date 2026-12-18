import tiktoken, pathlib
enc = tiktoken.get_encoding('o200k_base')
print(sum(len(enc.encode(p.read_text(encoding='utf-8'))) for p in pathlib.Path('knowledge').rglob('*.md')), 'tokens')