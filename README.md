# carta-mestra

**A carta que vende já foi escrita.** A carta-mestra é uma skill gratuita de copy de resposta direta, em português, treinada em 294 cartas de venda campeãs analisadas bloco a bloco. Ela escreve, estrutura e revisa cartas de venda, páginas longas, VSLs, advertoriais, e-mails de lançamento, anúncios, upsells, headlines, leads, Big Ideas, bullets, ofertas, garantias e P.S.

Funciona no **Claude**, no **ChatGPT** e no **Gemini**.

Site: https://carta-mestra.pages.dev

## Instalação

### Claude Code e outros agentes (Cursor, Codex, Windsurf...)

```bash
npx skills add wandersong/carta-mestra
```

Ou copie a pasta manualmente:

```bash
git clone https://github.com/wandersong/carta-mestra
cp -r carta-mestra/skills/carta-mestra ~/.claude/skills/
```

### Claude.ai (app e site)

1. Baixe este repositório como ZIP e compacte só a pasta `skills/carta-mestra`.
2. Em **Configurações → Capacidades → Skills**, envie o ZIP.
3. Peça "escreva uma carta de vendas para..." e a skill entra sozinha.

### ChatGPT e Gemini: um comando baixa o pacote

```bash
npx degit wandersong/carta-mestra/gpt-gemini carta-mestra
```

A pasta traz `INSTRUCOES.md` e os 10 arquivos de conhecimento em `conhecimento/`.

### ChatGPT (GPT personalizado)

1. Em **Explorar GPTs → Criar → Configurar**, cole o conteúdo de [`gpt-gemini/INSTRUCOES.md`](gpt-gemini/INSTRUCOES.md) em **Instruções**.
2. Em **Conhecimento**, anexe os 10 arquivos da pasta `conhecimento/`.
3. Salve. Pronto.

### Gemini (Gem)

1. Em **Gems → Novo Gem**, cole o conteúdo de [`gpt-gemini/INSTRUCOES.md`](gpt-gemini/INSTRUCOES.md) nas instruções.
2. Envie os mesmos 10 arquivos de `conhecimento/` (o Gem aceita até 10, cabe exato).

## Como usar

Peça do jeito que você fala:

- "Escreva a carta de vendas do meu curso de confeitaria."
- "Me dê 20 headlines para esse e-book."
- "Por que essa página não converte?" (cole a página)
- "Modele esta carta para o meu produto."
- "Transforme em roteiro de VSL e cinco e-mails de lançamento."

A skill segue um processo em 8 etapas: briefing, pesquisa, Big Idea e one-pager, tipo de lead, headline/dek/lead, corpo, oferta e fechamento, revisão. Entrega a carta completa com os blocos marcados, mais headlines e leads alternativos para teste A/B.

## Como foi treinada

Cada peça foi lida inteira (as digitalizadas, página por página como imagem) e analisada bloco a bloco: headline, lead, Big Idea, mecanismo, prova, oferta, garantia, fechamento e P.S.

De 205 cartas, os arquivos `swipe-*.md` trazem também o **esqueleto completo**: a sequência inteira de blocos, do título ao último P.S., com a função, a técnica e o peso de cada um, mais como modelar a carta para outro produto.

| Referência | O que tem |
|---|---|
| `metodo.md` | O método completo: pesquisa, Big Idea, os 6 tipos de lead, consciência e sofisticação, estrutura bloco a bloco, revisão |
| `leads-e-big-idea.md` | Manuais tirados de livros e apostilas de resposta direta: leads, Big Idea, regra do um, headlines |
| `segredos-de-copy.md` | Modelos com lacunas: headlines, bullets, promessa, carta rápida, e-mails, diagnóstico |
| `padroes-e-bancos.md` | Banco de headlines por fórmula, aberturas, mecanismos, bullets, provas, ofertas, garantias, fechamentos e P.S. |
| `swipe-hall-da-fama.md` | 38 cartas entre as mais lucrativas da resposta direta |
| `swipe-filtros.md` | 73 cartas por tipo de lead e emoção, quatro com mais de 45 páginas |
| `swipe-segredo-promessa.md` | 38 cartas de lead de segredo e de promessa |
| `swipe-financeiro.md` | 47 cartas de primeira venda e de back-end (assinatura, clube, vitalício) |
| `swipe-saude-e-assinaturas.md` | 27 cartas de saúde e assinaturas, algumas brasileiras |
| `swipe-classicos.md` | 71 anúncios, cartas e newsletters clássicas dos Estados Unidos |


## Licença

MIT. Use, adapte e compartilhe.
