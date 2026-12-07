# Atila's Client — filme de apresentação v2 (9:16)

**Entrega:** `atila-apresentacao-v2-9x16.mp4` — 1080×1920, 30 fps, H.264 + AAC, **4 min 29 s**, −14 LUFS.
Destino exibido no filme: **atilaclient.tech**.

## O que mudou em relação à v1
A v1 foi considerada "simples, muito print, pouco desenvolvimento gráfico, rápida demais e sem aprofundar no app". A v2:
- **Aprofunda o app inteiro** (17 cenas): painel, lista de silenciar/banir, "Testar uma frase", opções de moderação,
  mensagens automáticas, conexão do robô (3 formas de entrar), chat ao vivo com ações marcadas, streamer favorita (sentinela),
  estatísticas, resumo da live, configurações (importar backup, alterar senha, instalar como app) e "pode fechar a aba".
- **Usa o app real em movimento**: gravações de interação (digitando, ativando, buscando, favoritando), não prints parados.
- **Desenvolve o grafismo**: cada cena tem uma ideia própria — prancha de herbário na abertura, sobrecarga de chat, diagrama do caminho
  da mensagem, tipografia cinética do "normalizador" (SP4M → spam), livros de registro, anel de intervalo + carrossel de mensagens,
  linha do tempo da sentinela, gráfico de barras redesenhado, pergaminho do resumo, caderno de configurações.
- **Ritmo calmo**: locução ~2 palavras/s, textos-chave ≥1,6 s na tela, respiros finais em cada cena.

## Direção de arte e som
Identidade real do app (Herbário da raposa, Art Nouveau, tema claro): papel, floresta, terracota, ouro; Fraunces + Source Sans 3;
raposa original do app. Transição única entre cenas (painel floresta com filete dourado). Textura de papel discreta.
Narração pt-BR gerada com Gemini TTS (voz "Kore"; modelos 3.1 nas cenas 1–9 e 3.8 nas cenas 10–17, com ritmo igualado). Trilha (Ré maior, 76 bpm) e
efeitos sintetizados por código — sem material de terceiros.

## Fidelidade — real × ilustração
- **Real:** todas as telas do app, os textos de interface e as ações do robô (silenciar/banir) gravados contra um SuperLive simulado.
- **Dados de demonstração:** usuária fictícia "Aurora", números das estatísticas, histórico e usuários de chat. Onde há números,
  o filme avisa "dados de demonstração".
- **Ilustração:** bolhas de chat das cenas 1–2, diagramas, ícones, gráficos redesenhados e a cena "pode fechar a aba".
- Nada de métricas de clientes, depoimentos, preços ou integrações inventadas.

## Pontos de atenção (para revisão humana antes de publicar)
1. **Escute a locução inteira.** Foi verificada só por medições (volume, pico, silêncio). Pronúncia de "Átila Client" e de
   "atila client ponto tech" precisa de ouvido humano. As cenas 10–17 usam outro modelo de voz e foram aceleradas para igualar o ritmo.
2. **Regra fixa do nome "w"**: o robô bane quem tem exatamente o nome "w" (código `engine.py`), regra que não é configurável nem citada no portal ou na
   documentação. O filme diz "aplica as regras que você escolheu"; a regra fixa existe além delas.
3. **O que o produto não faz** (e o filme não afirma): não apaga mensagens, não é inteligência artificial (compara palavras cadastradas), não avisa por
   e-mail/celular, a vigia da streamer favorita não é instantânea (consulta em intervalos), a imunidade por diamantes não foi confirmada contra o serviço real,
   e o produto depende de uma API não oficial do SuperLive (pode mudar ou violar termos).
4. A exigência "o robô precisa ser moderador da live" é mostrada como aviso; no ambiente de gravação o mock não recusa ações.

## Revisão e correções
Revisores (arte/ritmo, QA visual, fatos, som/pós). Correções aplicadas: frase sem respaldo removida (cena 10), títulos que exageravam
("não se deixa enganar" → "Reconhece disfarces comuns"; "Registra tudo" → "Registra as ações"), celular vazio na cena 10, celulares maiores e quadros mais
cheios nas cenas 5, 6, 8, 12, 13 e 14, nova cena 17 (Configurações), lint (fontes e animações por transform) e normalização de loudness (−14 LUFS).
Limitações conhecidas: algumas linhas-guia das etiquetas foram posicionadas à mão sobre a inclinação 3D; a vozes das cenas 10–17 soam um pouco diferentes das 1–9.

## Editável
`projeto-v2/` é um projeto HyperFrames (HTML + GSAP): cenas em `compositions/`, `timing.json`, `assets/` (clips reduzidos), scripts em `fonte-v2/` (análises do app em `fonte-v2/analise-do-app/`).

---

# Filme v4 — venda para AGÊNCIAS (9:16)

**Entrega:** `atila-apresentacao-v4-agencias-9x16-leve.mp4` — 1080×1920, 30 fps, H.264 + AAC, **5 min 26 s**, −14,4 LUFS (versão leve, <30 MiB para envio no chat; a versão em alta qualidade foi gerada na sessão, 140 MB, e não cabe no repositório).
Sem endereço, e-mail ou contato no final (o envio é direto no chat).

## O que é
Apresentação em "emulador de celular" para vender o serviço a agências: app da criadora (cenas 1–17), painel ADM (18–21), a questão do IP (22–24), custos mensais "picotados" e rotulados "estimativa" (25–28), suporte de instalação (28), transparência sobre a API não oficial (29) e "pode fechar a aba" (30–31).
A locução é a **voz gravada pelo próprio vendedor** (`projeto-v4/assets/narracao.mp3`), alinhada a 31 cenas por pausas de silêncio (`fonte-v4/mktiming3.py`). Trilha e efeitos sintetizados por código (`fonte-v4/mix3.py`), sem material de terceiros.

## Como reconstruir
- Gravações do app ATUAL (origin/main) em `fonte-v4/captura/` contra o ambiente de demonstração em `fonte-v4/demo/` (SuperLive simulado, proxies SOCKS5 de mentira, dados fictícios "Aurora"). `projeto-v4/assets/clips/` tem os clipes já reduzidos (584 px, só para referência; o filme foi renderizado com os originais de 780 px).
- Projeto HyperFrames em `projeto-v4/` (`compositions/s01…s31.html` + `.sfx.json`, `timing.json`). `fonte-v4/build_root3.py` gera o `index.html`; `fonte-v4/mix3.py` gera `mix.wav`, que é juntado ao vídeo renderizado com ffmpeg (o render do HyperFrames sai sem áudio quando o `mix.wav` não existia ao montar o índice).

## Pontos de atenção (revisão humana antes de enviar)
1. **Custos são estimativas** (servidor ~R$35, domínio ~R$5, IP fixo BR R$20–35 por IP). O preço do IP fixo brasileiro **não foi confirmado**: cote com o fornecedor e, se mudar, ajuste a locução e as cenas 25–27.
2. **Ranking de diamantes e mensagem privada** só foram testados contra o SuperLive simulado. **Imunidade por diamantes** não é citada.
3. **Fala sobre API não oficial (cena 29)** mantida de propósito: é o maior risco do negócio.
4. **Bug do app encontrado ao gravar** (não corrigido, fora do escopo): em Estatísticas, "Ações por dia" mostra sempre a data de hoje, porque `parseDate` (`lib/core/models/models.dart`) acrescenta "Z" a datas sem hora ("2026-11-18Z") e o parse falha. O filme evita esse trecho. Vale corrigir antes de mostrar o app ao vivo.
5. **Capacidade do demo:** no clipe do ADM, "Adicionar IP" levou a capacidade de 2 IPs/14 vagas para 3 IPs/21 vagas. Os números são do ambiente de demonstração.
6. Cenas com dados ilustrativos (não do clipe): "Live 1/2/3" na cena 21 (marcadas como exemplo), fichas de usuários da cena 20, barras de "Ações por dia" da cena 13.
7. Flutter 3.47 exigiu um import extra (`CupertinoPageTransitionsBuilder`) para compilar; aplicado só numa cópia, o repositório do app não foi alterado.
8. Escute a locução com o vídeo: o alinhamento foi feito por silêncios, sem transcrição; pode haver deslocamentos de ~0,5 s em frases.
