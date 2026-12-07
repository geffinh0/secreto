# Atila's Client — roteiro da narração v3 (estado atual do app, versão para venda)

Base: roteiro da v2 + mudanças que entraram na `main` depois da v2 (modo escuro, ranking de diamantes por live com DM para a streamer,
imunidade mínima 30, 7 criadoras por IP no painel de agências, pacote de entrega). Ritmo: ~2 palavras por segundo (≈ 4 min 40 s).
Marcas: **[NOVO]** = cena nova; **[ALTERADO]** = texto mudou; **[OPCIONAL]** = só entra se você confirmar.

| # | Narração | Tela |
|---|---|---|
| 1 | Toda live tem um chat que não para. | Abertura de herbário, chat correndo |
| 2 | E quem modera sozinha precisa ler tudo, o tempo todo, sem perder o ritmo da live. Basta uma palavra fora do lugar, e o clima muda. | Sobrecarga de chat |
| 3 | Esse é o Átila Client: um robô que entra na sua live, lê o chat em tempo real, e aplica as regras que você escolheu. | Revelação + painel |
| 4 | Cada mensagem faz o mesmo caminho. O robô lê, compara com a sua lista, e, se bater, silencia ou bane. E as ações ficam registradas. **[ALTERADO]** | Diagrama do caminho da mensagem |
| 5 | No painel, você vê de relance: a live está no ar, quantas ações o robô já fez, quantas regras estão ativas, e quantas mensagens esperam na fila. | Painel |
| 6 | Você monta a sua lista em dois grupos: palavras para silenciar, e palavras para banir. Adicione uma a uma, ou várias de uma vez. Ative, desative, ou remova, quando quiser. | Moderação |
| 7 | O robô reconhece disfarces comuns: número no lugar de letra, letra esticada, pontos no meio. E antes de confiar nas regras ao vivo, você testa uma frase. Aqui, S P quatro M é pego como spam. Já chatas, sem o curinga, passa. **[ALTERADO]** | "Testar uma frase" |
| 8 | Você decide como o robô age. Pode desligar a moderação automática, e deixar o robô só observando. Ou ligar o banimento permanente, que vale além daquela live. Há também a imunidade por diamantes, opcional, com mínimo de trinta. **[ALTERADO]** **[OPCIONAL]** | Opções do robô |
| 9 | O robô também fala por você. Monte uma fila de mensagens, escolha o intervalo, a partir de dez segundos, e arraste para reordenar. Elas saem em ordem, em repetição, enquanto a live estiver no ar. | Mensagens automáticas |
| 10 | Para conectar a conta do robô, escolha como entrar: e-mail e senha, celular, ou código por e-mail. E lembre: a streamer precisa adicionar o robô como moderador da live. | Conectar o robô |
| 11 | Informe o ID da live, e inicie. O chat aparece em tempo real, e cada ação do robô fica marcada: silenciado, ou banido. | Chat ao vivo |
| 12 | Não sabe o ID da live? Busque pelo ID público da streamer, e marque como favorita. O robô fica de olho em segundo plano, e quando ela abre a live, ele entra sozinho, em alguns instantes. Se a live acaba, ele espera a próxima. **[ALTERADO]** | Sentinela |
| 13 | Nas estatísticas, você acompanha as ações no total, as palavras mais acionadas, as lives recentes, e as ações por dia, em sete, trinta, ou noventa dias. **[ALTERADO]** | Estatísticas |
| 14 | E pode ligar o ranking de diamantes por live: ao fim de cada live pública, o app guarda quem enviou quantos diamantes, com um botão para copiar. **[NOVO]** | Ranking por live |
| 15 | Se quiser, o robô também envia esse ranking para a streamer, por mensagem privada, cerca de um minuto depois do fim da live. Ele nunca gasta moedas: se a conversa custar moedas ou estiver bloqueada, nada é enviado. **[NOVO]** **[OPCIONAL]** | Opção de DM + estado do envio |
| 16 | E a cada live encerrada, um resumo no histórico da conta: duração, mensagens vistas, e moderações. | Resumo da live |
| 17 | O app combina com o seu gosto: em Configurações, em Aparência, escolha automático, claro ou escuro, e a troca é na hora. **[NOVO]** | Modo escuro |
| 18 | E tem mais, em Configurações: importar suas palavras e mensagens de um arquivo de backup, sem apagar nada, alterar a senha, e, se o seu navegador permitir, instalar o Átila Client como app no celular. | Configurações |
| 19 | Para agências: cada agência tem um código de cadastro, e o painel administrativo mostra as usuárias e a capacidade por endereço de saída, com até sete criadoras por IP. Para crescer, é só adicionar um IP pelo painel. **[NOVO]** **[OPCIONAL: só para agências]** | Painel administrativo |
| 20 | Para quem vai operar o serviço, o pacote de entrega traz instalação guiada, atualização, backup e restauração, e guias de operação e de manutenção. **[NOVO]** **[OPCIONAL: só para comprador]** | Pacote de entrega |
| 21 | Pode fechar a aba. O robô roda no servidor, e continua trabalhando enquanto você descansa. | Fechar a aba |
| 22 | Átila Client. Moderação automática para as suas lives. **[CTA: a definir — contato ou endereço]** | Encerramento |

## Notas de honestidade (não entram na locução)
- Cenas 8 (imunidade), 14 e 15 (ranking e DM): no código e na documentação, estão testadas **só contra o SuperLive simulado**; contagem de
  combos e envio de DM vêm do app decompilado, sem presentes reais capturados. Só inclua se você já viu funcionar numa live real.
- O produto usa a API **não oficial** do SuperLive (pode mudar ou limitar a qualquer momento). Isso fica fora da locução, mas deve estar no
  contrato (o seu `CHECKLIST_VENDEDOR.md` já pede isso).
- "7 criadoras por IP" é o limite padrão do código; o próprio checklist pede testar o IP brasileiro 30 a 60 min antes de prometer.
- O robô só silencia/bane se for **moderador** da live; ele não apaga mensagens, não usa IA e não avisa por e-mail ou celular.
