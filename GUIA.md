# Vídeos do robô: como fazer dois por dia

Dois vídeos verticais por dia, às 11:00 e às 18:00 de Manaus (1080x1920), com o robô Bipo num dia e a capivara Capi no outro. Tudo é montado por código, sem vídeo pago.

**O robô se chama Bipo.** Ele é curioso, engraçado e tenta entender os humanos. Falar o nome quando couber ("Eu sou o Bipo"), sem repetir em toda frase, e usar #bipo na legenda.

## Cronograma (um dia sim, um dia não)
- **Dia do Bipo** (30/12, 01/01, 03/01...): 2 vídeos dele, sobre curiosidades e IA. **Mínimo de 40 segundos** (ideal 42 a 50).
- **Dia do personagem novo** (31/12, 02/01, 04/01...): 1 "E se...?" e 1 "Nessa cidade". **1 minuto e pouco** (1:05 a 1:15). Personagem: **Capi**, a capivara repórter, calma até no caos (chapéu de repórter, terno vermelho, gravata azul, microfone amarelo, olhos meio fechados). Desenho em `estudio/capi/desenho-das-opcoes.html` (bloco P1). Voz: Rebeca `0cbJtWrvYRsXFL9VQf9b`, `eleven_v4`, uma versão só, cerca de 1.100 letras faladas = 72 s = 551 créditos.

## Formato "Nessa cidade" (desenho 2D, só ritmo e estrutura da referência)
1. Regra maluca logo na primeira frase. 2. Como funciona, com um elemento visual que aparece em todo mundo. 3. Dois ou três exemplos rápidos, cada um maior que o outro. 4. Quem tentou burlar. 5. Alguém comum quebra tudo. 6. Virada ou pergunta no fim.
Troca de cena a cada 3 a 5 segundos. História, personagem, falas e desenhos sempre nossos.

## Como montar um vídeo da Capi (estúdio em `estudio/capi/`)
1. Gerar a voz e salvar `PASTA/voz.mp3`. Escrever `PASTA/frases.txt`, uma linha para cada trecho entre pausas (a voz da Rebeca não devolve o tempo das palavras).
2. `python3 estudio/capi/tempos.py PASTA`: compara pausas e frases. O número de letras por segundo deve ficar parecido (12 a 20); se não, juntar ou separar linhas. Gera `palavras.json` e `blocos.json`. Para alongar, `PASTA/pausas.json` com `{"3":0.3}` (segundos a mais antes da frase 3).
3. `PASTA/som.json` (efeitos e trechos sem música) e `estudio/capi/audio.py PASTA`.
4. `PASTA/cena.js` com `cena(t)`, usando as peças de `kit.js` e os bichos de `bichos.js` (galinha, dino, preguica, tatu, cavalo, cao, carro, arvore, quintal) (capi, gente, cidade, sala, nuvem, balao, title...). Copiar do último vídeo da Capi.
5. `bash estudio/capi/ver.sh PASTA "1,5,9" SAIDA PYTHON`: junta tudo em `cena.html` e faz folhas de quadros para OLHAR. Depois `bash estudio/monta.sh PASTA` (uns 2 minutos, rodar em segundo plano).
Títulos em y 270 a 350, pés dos personagens em y 1300, legenda em y 1345 a 1525.

## Para a conta poder monetizar
- Tudo original: texto, personagem, desenho, som. Nada de trecho ou música dos outros.
- Sempre `isAiGenerated: true`.
- Não pedir curtida, marcação ou compartilhamento ("marca alguém", "curte se"). Pergunta de verdade sobre o tema pode.
- Sempre animado: nada de imagem parada, sequência de fotos, vídeo em looping ou só texto na tela.
- Fatos conferidos. Temas variados, sem repetir roteiro.

## Temas em alta (pedido da pessoa em 30/12: "lembre de pegar coisas virais")
- Antes de escolher o tema, pesquisar na internet o que está em alta no Brasil nos últimos dias: assuntos, memes, perguntas, notícias leves, novidades de IA, datas.
- Dar preferência a tema em alta que combine com o Bipo ou com a Capi. Se nada combinar, usar um tema que sempre interessa (dinheiro, celular, trabalho, comida, sono, bichos, medo, "você sabia").
- Pegar o ASSUNTO e o jeito de prender, nunca o vídeo, a fala, a música ou o personagem de outra pessoa.
- Primeira frase forte, nos 2 primeiros segundos. Virada ou surpresa no final.
- Evitar tragédia, política, fofoca de pessoa real e boato. Conferir a data e os fatos.
- Anotar em fontes.md por que o tema está em alta. Não prometer que vai viralizar.

## Duas redes (Metricool, marca 9446550)
- Instagram e TikTok (@bipo.robo), ligados em 30/12. Agendar um post separado para cada rede, no mesmo horário.
- No TikTok, o `tiktokData.title` é OBRIGATÓRIO, junto com `isAigc: true` e `privacyOption: PUBLIC_TO_EVERYONE`.
- Plano grátis: 20 posts por mês, contando um por rede.

## Passo a passo
1. **Tema.** Ver a tabela "Já feitos" e não repetir. Rodar os estilos: humor, dica de IA, curiosidade, trabalhar com IA, ache a mentira, teste de preço, série "Dia N", **"E se...?"** (ideias em `IDEIAS.md`).
2. **Fatos.** Curiosidade e dica: conferir em pelo menos 2 fontes boas e anotar os links em `fontes.md` na pasta do vídeo. Sem fonte, trocar de tema. Nada de saúde, política, dinheiro garantido ou pessoa real.
3. **Roteiro.** Gancho nos 2 primeiros segundos, frases curtas, final com uma pergunta de verdade sobre o tema (nada de "marca alguém", "curte" ou "salva"). Texto original.
4. **Voz.** ElevenLabs `eleven_v4`, voz Paulo `o1OFbwdvCgUIEgO4HfqF`, 1 geração. Guardar os tempos das palavras em `palavras.json` ([texto, início, fim], sem as marcações entre colchetes).
5. (Jeito novo, desde 01/01: `estudio/bipo/base.html` + `PASTA/cena.js` com `vis(t)`, `humor(t)` e `acena(t)`; som com `estudio/capi/audio.py` e `"musica":"bipo"` no `som.json`; quadros com `BASE=estudio/bipo/base.html bash estudio/capi/ver.sh ...`.) **Pasta nova** em `videos/AAAA-MM-DD-estilo-tema/`, copiando `cena.html` e `audio.py` do último vídeo. Mudar em `cena.html`: `G` (grupos de legenda), `vis(t)` (o que aparece em cima), as caras em `face(t)` e os gestos em `draw(t)`. Em `audio.py`: pausas e efeitos.
6. `python audio.py PASTA PASTA` (precisa de numpy e scipy), `node estudio/render.js PASTA ver 1,5,9...` e OLHAR os quadros. Nada cortado, nada em cima da legenda, português certo.
7. `bash estudio/monta.sh PASTA`, olhar uma folha de quadros, conferir duração e volume.
8. Commit e push na `main`. Link público: `https://raw.githubusercontent.com/novelinhas3dstudio/videos-do-robo/main/PASTA/video.mp4`. Conferir que abre.
9. Agendar no Instagram (REEL) e no TikTok, um post para cada, com legenda curta, 3 a 5 hashtags e aviso de conteúdo feito com IA.

Textos da legenda ficam entre y 222 e 392; desenhos entre y 430 e 950; o robô ocupa de 960 para baixo.

## Adiantados (ver ANTES de fazer vídeo novo)
Os vídeos de 31/12 a 02/01 foram liberados pela pessoa e estão TODOS agendados no Metricool nas duas redes (30/12, 20:37): não refazer nem agendar de novo. O próximo dia a fazer é 03/01 (Bipo). Em janeiro, 8 dos 20 posts grátis já estão usados por 01 e 02/01.

## Já feitos
| Data | Estilo | Tema | Pasta |
|---|---|---|---|
| 2026-12-30 | curiosidade e IA | As letras tortas do "não sou um robô" | videos/2026-12-30-curiosidade-letras-tortas |
| 2026-12-30 | humor | Vida de robô: gostei mais do primeiro | videos/2026-12-30-humor-vida-de-robo |
| 2026-12-31 | nessa cidade | É proibido reclamar | videos/2026-12-31-nessa-cidade-proibido-reclamar |
| 2026-12-31 | e se | Promessa de Ano Novo fosse obrigatória | videos/2026-12-31-e-se-promessa-obrigatoria |
| 2027-01-01 11:00 | curiosidade | O calendário está errado (setembro = sete) | videos/2027-01-01-curiosidade-calendario-errado |
| 2027-01-01 18:00 | IA | Por que a IA inventa resposta | videos/2027-01-01-ia-por-que-inventa |
| 2027-01-02 11:00 | nessa cidade | Toda mentira vira um pato | videos/2027-01-02-nessa-cidade-mentira-vira-pato |
| 2027-01-02 18:00 | e se | A internet acabasse por um dia | videos/2027-01-02-e-se-internet-acabasse |
| 2026-12-30 (extra, pedido da pessoa) | e se | Todos os animais voltassem à forma antiga | videos/extra-e-se-forma-antiga |
