# Chico, o Protagonista

Joguinho em estilo mangá: lixar as matrizes sem matar a peça. Um arquivo só, sem build.

- **No ar:** projeto próprio na Vercel.
- **Rank:** tabela `chico_pontos` e view `chico_rank` no Supabase `evolution-strava`. SQL em `banco/`.
- **Zerar o rank:** suba `VERSAO` no `index.html`.
- **Teste**: `python3 testes/jogo.py` joga tudo com toque e rank simulado.
- **Arte:** `arte/*.webp`. Quadros do mangá e as poses do jogo no mesmo traço.
- **Treino e dicas:** treino de 4 passos na primeira vez; cada fase tem uma dica na estreia, com o relógio parado. Progresso, estrelas e conquistas ficam só no aparelho (`localStorage`, chave `chico`).
- **Rank:** só a história completa pontua. Fase avulsa, pelo menu Fases, não vale.
- **App:** `manifest.webmanifest` e `sw.js` deixam instalar e jogar sem internet. Arquivo novo em `arte/` precisa entrar na lista do `sw.js`. Teste: `python3 testes/app.py`.
- **npc_:** todo nome aparece com `npc_` na frente, menos o dele (`EU` no `index.html`). No banco fica o nome digitado.
- **Música:** tabela `MUS`, uma por fase, sintetizada na hora. Teste: `python3 testes/som.py`.
