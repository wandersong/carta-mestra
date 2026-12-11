"""Gera gpt-gemini/ a partir de skills/carta-mestra: INSTRUCOES.md (até 8000 caracteres) e conhecimento/ (as 10 referências)."""
import re, shutil, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
skill = root / 'skills' / 'carta-mestra'
out = root / 'gpt-gemini'
t = (skill / 'SKILL.md').read_text(encoding='utf-8')
body = re.sub(r'^---.*?---\n', '', t, flags=re.S)
# a tabela de arquivos repete o que o mapa rápido já diz: sai na versão GPT/Gem
body = re.sub(r'\| Arquivo \| Quando abrir \|.*?\n\n', '', body, flags=re.S)
body = re.sub(r'O material de apoio está em `references/`\.[^\n]*', 'Os 10 arquivos anexados como conhecimento são o seu material de apoio. Consulte o arquivo indicado em cada etapa antes de escrever; não escreva de memória o que está documentado ali.', body)
# cartas completas só existem na instalação local do Claude
body = re.sub(r'## Cartas completas.*?\n\n(?=## )', '', body, flags=re.S)
body = body.replace('references/', '').strip() + '\n'
assert len(body) <= 8000, f'INSTRUCOES.md com {len(body)} caracteres (limite 8000)'
(out / 'INSTRUCOES.md').write_text(body, encoding='utf-8', newline='\n')
dst = out / 'conhecimento'
if dst.exists(): shutil.rmtree(dst)
shutil.copytree(skill / 'references', dst)
print('INSTRUCOES.md:', len(body), 'caracteres;', len(list(dst.iterdir())), 'arquivos de conhecimento')
