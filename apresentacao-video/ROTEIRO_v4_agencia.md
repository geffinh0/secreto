# Atila's Client — roteiro da narração v4 (venda para agência)

Para você gravar a voz. Primeira pessoa onde é você falando (suporte). Sem contato nem endereço no final (você manda direto no chat).
Ritmo sugerido: calmo, ~2,3 palavras/s (≈ 5 min 30 s). Cada bloco tem a tela que vai acompanhar (apresentação em emulador de celular).

| # | Narração | Tela |
|---|---|---|
| **1 · O problema e a solução** | | |
| 1 | Toda live tem um chat que não para. | Abertura de herbário |
| 2 | E quem modera sozinha precisa ler tudo, o tempo todo, sem perder o ritmo da live. Basta uma palavra fora do lugar, e o clima muda. | Sobrecarga de chat |
| 3 | Esse é o Átila Client: um robô de moderação para lives do SuperLive. Ele entra na live, lê o chat em tempo real, e aplica as regras que a criadora escolheu. | Revelação + painel |
| 4 | Cada mensagem faz o mesmo caminho. O robô lê, compara com a lista, e, se bater, silencia ou bane. E as ações ficam registradas. | Caminho da mensagem |
| **2 · O app da criadora (no celular)** | | |
| 5 | No painel, a criadora vê de relance: a live está no ar, quantas ações o robô já fez, quantas regras estão ativas, e quantas mensagens esperam na fila. | Painel |
| 6 | Ela monta a lista em dois grupos: palavras para silenciar, e palavras para banir. Adiciona uma a uma, ou várias de uma vez. Ativa, desativa, ou remove, quando quiser. | Moderação |
| 7 | O robô reconhece disfarces comuns: número no lugar de letra, letra esticada, pontos no meio. E antes de confiar nas regras ao vivo, ela testa uma frase. Aqui, S P quatro M é pego como spam. Já chatas, sem o curinga, passa. | Testar uma frase |
| 8 | Ela decide como o robô age. Pode desligar a moderação automática, e deixar o robô só observando. Ou ligar o banimento permanente, que vale além daquela live. | Opções do robô |
| 9 | O robô também fala por ela. Uma fila de mensagens, com intervalo a partir de dez segundos, e é só arrastar para reordenar. Elas saem em ordem, em repetição, enquanto a live estiver no ar. | Mensagens automáticas |
| 10 | Para conectar a conta do robô, três jeitos: e-mail e senha, celular, ou código por e-mail. E a streamer precisa adicionar o robô como moderador da live. | Conectar o robô |
| 11 | Com o ID da live, é só iniciar. O chat aparece em tempo real, e cada ação do robô fica marcada: silenciado, ou banido. | Chat ao vivo |
| 12 | Sem o ID da live? Busca pelo ID público da streamer, marca como favorita, e o robô fica de olho em segundo plano. Quando ela abre a live, ele entra sozinho, em alguns instantes. Se a live acaba, ele espera a próxima. | Sentinela |
| 13 | Nas estatísticas: ações no total, palavras mais acionadas, lives recentes, e ações por dia, em sete, trinta, ou noventa dias. | Estatísticas |
| 14 | E dá para ligar o ranking de diamantes por live: ao fim de cada live pública, o app guarda quem enviou quantos diamantes, com um botão para copiar. Se quiser, o robô manda esse ranking para a streamer, por mensagem privada, sem nunca gastar moedas. **[OPCIONAL: só se você já viu funcionar numa live real]** | Ranking + DM |
| 15 | A cada live encerrada, um resumo no histórico: duração, mensagens vistas, e moderações. | Resumo da live |
| 16 | E o app muda de cara: em Configurações, em Aparência, automático, claro ou escuro, na hora. | Modo escuro |
| 17 | Ainda em Configurações: importar palavras e mensagens de um backup, sem apagar nada, trocar a senha, e instalar como app no celular, quando o navegador permitir. | Configurações |
| **3 · O painel da agência (ADM)** | | |
| 18 | Agora, o lado de quem opera: o painel administrativo. Ele tem uma conta própria, separada da conta de streamer. | Login da Administração |
| 19 | Em Agências, você cria cada agência e recebe um código de cadastro. Só quem tem o código consegue se cadastrar. Dá para pausar novos cadastros, ou gerar um código novo, quando quiser. | Aba Agências |
| 20 | Em Usuários, você acompanha as criadoras: o estado do robô, a agência, a streamer favorita. Se alguém esquecer a senha, é só liberar a troca: o sistema gera uma senha provisória, de uso único. | Aba Usuários |
| 21 | E em Sessões ativas, você vê quais lives estão sendo moderadas agora, e como está cada conexão. | Aba Sessões ativas |
| **4 · A questão do IP** | | |
| 22 | Agora, o ponto que decide o tamanho do negócio: o IP. O SuperLive amarra a conta do robô ao IP em que ela foi conectada. Por isso o sistema usa IPs fixos brasileiros, e cada IP atende até sete criadoras. | Diagrama: criadoras → IP |
| 23 | No bloco Capacidade, você enxerga tudo: quantos IPs, quantas vagas livres, quantas lives agora, e se cada IP está com a rede ok. Se um IP cair, só as criadoras daquele IP ficam sem moderação, até ele voltar. O sistema retoma sozinho. | Painel: Capacidade |
| 24 | Precisa de mais criadoras? Contrata mais um IP fixo, cola o endereço em Adicionar IP, e o sistema testa a conexão. Funcionou? São mais sete vagas, na hora, sem reiniciar nada. | Adicionar IP |
| **5 · Custos (estimativas, por mês)** | | |
| 25 | E quanto custa manter? Vou picotar por mês, e são valores de referência, que variam por fornecedor. | Título |
| 26 | O servidor, simples, com dois processadores e quatro gigas de memória: na faixa de trinta e cinco reais por mês. O domínio: uns cinco reais por mês, pagos no ano. E o endereço seguro, o HTTPS, é automático, sem custo à parte. | Cartão: servidor + domínio |
| 27 | O IP fixo brasileiro: na faixa de vinte a trinta e cinco reais por mês, por IP. E cada IP atende sete criadoras. | Cartão: IP |
| 28 | Somando, com um IP e sete criadoras: em torno de setenta reais por mês, uns dois reais por dia, ou uns dez reais por criadora. Com dois IPs e catorze criadoras: em torno de cem reais, uns sete reais por criadora. Quanto mais criadoras, menor o custo de cada uma. | Soma + custo por criadora |
| **6 · Suporte e fechamento** | | |
| 29 | E você não fica sem apoio: eu dou suporte para instalar e fazer rodar. A gente faz junto: prepara o servidor, liga o domínio, adiciona o IP, cria a agência, cadastra uma conta de teste, e agenda o backup. | Lista de passos |
| 30 | **[RECOMENDADO]** E sendo transparente: o sistema conversa com o SuperLive por um caminho não oficial. Se o SuperLive mudar alguma coisa, eu ajusto, dentro do suporte que a gente combinar. | Texto sóbrio |
| 31 | Pode fechar a aba. O robô roda no servidor, e continua trabalhando enquanto você descansa. | Fechar a aba |
| 32 | Átila Client. Moderação automática para as suas lives. | Encerramento (sem contato) |

## Contas por trás dos custos (para você conferir antes de gravar)
| Item | Estimativa usada | Base |
|---|---|---|
| Servidor 2 vCPU / 4 GB | ~R$ 35/mês | Planos de 4 GB no Brasil na faixa de R$ 30–33/mês em contrato de 24 meses ([comparativo 2026](https://hackceleration.com/pt/labs/brasileiro/vps-brasil)); sem contrato longo costuma ser mais caro (R$ 40–60) |
| Domínio | ~R$ 5/mês | Estimativa (~R$ 40–60/ano; confirme o valor do seu domínio) |
| IP fixo brasileiro (ISP/residencial estático) | R$ 20–35/mês por IP | Referência internacional de ~US$ 3–6 por IP/mês (ex.: [IPRoyal](https://iproyal.com/), [Bright Data](https://brightdata.com/proxy-networks/static-residential-ips)); **preço específico do Brasil não foi confirmado: cote com o seu fornecedor** |
| HTTPS | R$ 0 | Automático (Caddy), segundo o guia de instalação do pacote |
| **1 IP / 7 criadoras** | **~R$ 70/mês ≈ R$ 10 por criadora** | 35 + 5 + 30 |
| **2 IPs / 14 criadoras** | **~R$ 100/mês ≈ R$ 7 por criadora** | 35 + 5 + 60 (o servidor aguenta, segundo o guia; teste com sua carga) |

Troque os números por cotações reais antes de gravar. A locução diz "valores de referência"; se você fechar um preço, ajuste as falas 26–28.

## Notas de honestidade
- **Fala 30 (API não oficial)**: recomendo manter. É o maior risco do negócio (está no seu `MANUTENCAO_SUPERLIVE.md` e no `CHECKLIST_VENDEDOR.md`), e a agência decide melhor sabendo. Defina no contrato o período de suporte e se mudanças da API entram nele.
- **Fala 14**: ranking de diamantes e mensagem privada só foram testados contra o SuperLive simulado (os valores de combo vêm do app decompilado).
- **7 criadoras por IP**: é o padrão do código, medido em simulação. O seu checklist pede testar o IP brasileiro de 30 a 60 min antes de prometer.
- O robô só silencia ou bane se for moderador da live; não apaga mensagens, não usa IA, não avisa por e-mail ou celular.
