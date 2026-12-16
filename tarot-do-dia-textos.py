# Tarot do Dia — textos escritos de raiz (16/12/2026, pedido dele). Lido por gerar-tarot-do-dia.py.
# Uma linha por carta: endereço | o dia | trabalho e dinheiro | conselho
TEXTOS = """
arcano-00-o-louco|O dia abre uma porta que não estava nos planos. Entre com curiosidade e com os olhos abertos.|Uma ideia nova pede uma experiência pequena, antes de um grande investimento.|Dê um primeiro passo, mesmo sem ter o mapa todo.
arcano-01-o-mago|Tem nas mãos aquilo de que precisa. Hoje a palavra e o gesto andam juntos e fazem acontecer.|Bom dia para apresentar uma proposta, vender uma ideia ou começar o que está parado.|Escolha uma só coisa e leve-a até ao fim.
arcano-02-a-sacerdotisa|Nem tudo se mostra à primeira. O silêncio de hoje diz mais do que muita conversa.|Leia as letras pequenas e guarde os seus planos até estarem maduros.|Antes de responder, ouça o que sente.
arcano-03-a-imperatriz|Um dia fértil: o que tratar com carinho cresce. Cuide da casa, do corpo e de quem lhe quer bem.|As ideias dão fruto quando têm tempo. Invista no que tem qualidade e dura.|Ofereça a si a mesma atenção que dá aos outros.
arcano-04-o-imperador|Ordem e firmeza ajudam a resolver o que andava solto. Hoje é você quem marca o ritmo.|Organize contas, prazos e prioridades. Uma regra clara evita uma discussão.|Decida com calma e mantenha o que decidir.
arcano-05-o-hierofante|Um conselho de quem já passou pelo mesmo vale muito. As tradições também dão chão.|Siga o caminho certo: papéis em ordem, regras cumpridas, ajuda de quem sabe.|Pergunte a quem tem experiência, sem vergonha.
arcano-06-os-enamorados|Há uma escolha à espera, e ela pede verdade. O coração e a cabeça têm de se sentar à mesma mesa.|Uma parceria pode ajudar, se os valores forem os mesmos.|Escolha aquilo que consegue defender amanhã.
arcano-07-o-carro|O dia anda depressa e você leva as rédeas. Foco na estrada, sem olhar para cada distração.|Avanço num assunto que pedia decisão. Trate primeiro do mais importante.|Saiba para onde vai antes de acelerar.
arcano-08-a-forca|A calma vence onde a pressa falha. Hoje a sua força está na paciência e na doçura.|Uma conversa difícil corre melhor com voz baixa e argumentos claros.|Respire antes de reagir.
arcano-09-o-eremita|Pede-se um pouco de recolhimento. Longe do barulho, a resposta aparece.|Reveja, estude e confirme. Não é dia para decidir por pressão dos outros.|Guarde meia hora só para si.
arcano-10-a-roda-da-fortuna|Algo muda de posição, e nem tudo depende de si. Acompanhe o movimento sem se agarrar.|Um imprevisto pode trazer uma oportunidade. Tenha uma margem no tempo e no dinheiro.|Adapte o plano e siga em frente.
arcano-11-a-justica|O que é justo vem ao de cima. Bom dia para esclarecer, corrigir e pôr as coisas no lugar.|Contratos, contas e documentos pedem leitura atenta e números certos.|Seja honesto consigo antes de julgar alguém.
arcano-12-o-enforcado|O dia pede uma pausa. Vista de outro ângulo, a mesma situação muda de figura.|Um atraso serve para rever o plano. Não force uma resposta que ainda não está pronta.|Olhe para o problema ao contrário.
arcano-13-a-morte|Fecha-se um ciclo para outro poder começar. É carta de mudança, não de desgraça.|Largue um método, um gasto ou um hábito que já não serve.|Despeça-se do que acabou e agradeça.
arcano-14-a-temperanca|Um dia de equilíbrio, em que a medida certa resolve quase tudo.|Misture prudência com boa vontade. O dinheiro agradece moderação.|Faça um pouco de cada coisa, sem exageros.
arcano-15-o-diabo|Repare no que o prende: um vício pequeno, uma preocupação, uma dependência. Ver já é começar a soltar.|Desconfie do dinheiro fácil e das compras por impulso.|Diga um «não» que anda a adiar.
arcano-16-a-torre|Uma verdade pode abanar o que parecia seguro. O que cai já não tinha bons alicerces.|Um plano pode mudar de repente. Guarde cópias, confirme datas e mantenha a calma.|Não segure o que está a cair: pense no que vai construir.
arcano-17-a-estrela|Volta a esperança. O dia traz serenidade e a sensação de estar no caminho certo.|Um projeto ganha luz. Mostre o que sabe fazer e acredite no seu talento.|Faça um pedido e um gesto que o aproxime dele.
arcano-18-a-lua|As emoções sobem e nem tudo é o que parece. Deixe assentar antes de tirar conclusões.|Confirme duas vezes o que lhe disserem. Evite assinar com dúvidas.|Tome nota do que sonhou e do que sentiu.
arcano-19-o-sol|Dia claro e de boa disposição. A alegria atrai as pessoas certas.|O seu trabalho é visto e reconhecido. Bom momento para mostrar resultados.|Partilhe uma boa notícia com quem gosta de si.
arcano-20-o-julgamento|Uma chamada interior pede resposta. O que ficou em aberto no passado pode agora fechar-se bem.|Uma segunda oportunidade merece ser olhada com olhos novos.|Perdoe um erro antigo, seu ou de outra pessoa.
arcano-21-o-mundo|Completa-se algo importante. Pare um instante para reconhecer o caminho feito.|Termine e entregue. Uma etapa concluída abre a porta da seguinte.|Celebre, mesmo que seja uma vitória pequena.
carta-as-de-paus|Uma faísca nova acende a vontade. Aproveite o entusiasmo enquanto está quente.|Uma ideia de negócio ou de projeto merece ser escrita hoje.|Comece, nem que seja por dez minutos.
carta-dois-de-paus|Tem o mundo à frente e duas direções possíveis. O dia é bom para planear mais longe.|Compare opções e faça contas antes de se comprometer.|Pense onde quer estar daqui a um ano.
carta-tres-de-paus|O que lançou começa a dar sinal no horizonte. Falta pouco, continue a olhar em frente.|Contactos de fora e novos mercados podem abrir caminho.|Prepare já o passo que vem a seguir.
carta-quatro-de-paus|Cheira a festa e a casa cheia. Um dia para estar com os seus.|Uma base sólida dá descanso. Reconheça quem trabalhou consigo.|Convide alguém para a sua mesa.
carta-cinco-de-paus|Muitas vozes ao mesmo tempo. A discussão pode ser útil, se ninguém quiser só ganhar.|Há concorrência ou opiniões diferentes. Use-as para melhorar a sua ideia.|Escolha as batalhas que valem a pena.
carta-seis-de-paus|Chega um reconhecimento, talvez mais cedo do que esperava. Receba-o com gratidão.|Um bom resultado dá-lhe crédito. Fale do que conseguiu, sem medo.|Agradeça a quem o ajudou a chegar aqui.
carta-sete-de-paus|Pode ter de defender o seu lugar. Tem mais firmeza do que imagina.|Segure a sua posição com factos e boa educação.|Não ceda só por cansaço.
carta-oito-de-paus|Tudo acelera: mensagens, respostas, deslocações. Deixe espaço na agenda.|Um assunto parado pode desbloquear depressa. Responda a tempo.|Leia bem antes de carregar em «enviar».
carta-nove-de-paus|Há cansaço, mas também muita resistência. Está mais perto do fim do que parece.|Proteja o que já conquistou e não abra outra frente hoje.|Descanse um pouco e volte à carga.
carta-dez-de-paus|Anda a carregar peso a mais. Nem tudo tem de passar pelas suas mãos.|Distribua tarefas e recuse o que não lhe compete.|Pouse hoje uma responsabilidade que não é sua.
carta-valete-de-paus|Curiosidade, notícias e vontade de experimentar. Um dia leve e criativo.|Um curso, um contacto ou uma novidade pode despertar interesse.|Experimente algo pela primeira vez.
carta-cavaleiro-de-paus|A energia é muita e a paciência pouca. Use o impulso a seu favor.|Bom para avançar e para viajar em trabalho, desde que confirme os pormenores.|Conte até três antes de partir a correr.
carta-rainha-de-paus|Confiança, calor e presença. Hoje as pessoas reparam em si.|Lidere pelo exemplo e pela boa disposição. Uma equipa animada rende mais.|Vista uma cor que lhe dê força.
carta-rei-de-paus|Visão larga e vontade de fazer. O dia favorece quem assume a direção.|Pense no conjunto e entregue os pormenores a quem os faz bem.|Inspire os outros em vez de os apressar.
carta-as-de-copas|O coração abre-se. Um sentimento novo, ou renovado, quer ser recebido.|Trabalhe no que gosta e nota-se. A boa relação com as pessoas traz retorno.|Diga a alguém o bem que lhe faz.
carta-dois-de-copas|Encontro e entendimento. Uma conversa a dois aproxima mais do que muitos presentes.|Um acordo equilibrado serve bem aos dois lados.|Ouça até ao fim e só depois responda.
carta-tres-de-copas|Amizade, riso e partilha. Faz bem estar com quem torce por si.|Trabalho de grupo corre bem. Celebre um objetivo cumprido.|Ligue àquela pessoa de quem tem saudades.
carta-quatro-de-copas|Pode sentir-se sem vontade de nada. Talvez esteja uma oferta mesmo ao lado que ainda não viu.|Antes de recusar uma proposta, leia-a com atenção.|Levante os olhos e repare no que já tem.
carta-cinco-de-copas|Uma desilusão pede tempo, mas não ocupa a mesa toda. Ainda há taças de pé.|Uma perda pequena ensina onde pôr mais cuidado da próxima vez.|Conte o que ficou, e não só o que se perdeu.
carta-seis-de-copas|As boas recordações fazem companhia. Alguém do passado pode dar notícias.|Uma experiência antiga volta a ser útil. Recupere um contacto.|Faça um gesto simples e generoso.
carta-sete-de-copas|Muitas possibilidades e alguma ilusão. Separe o sonho daquilo que é possível agora.|Desconfie de promessas grandes. Peça números e prazos.|Escolha uma opção e deixe as outras em paz.
carta-oito-de-copas|Percebe que algo já não o preenche. Afastar-se também pode ser um ato de amor por si.|Se um caminho se esgotou, comece a desenhar outro com calma.|Pergunte-se o que procura de verdade.
carta-nove-de-copas|Satisfação e prazer nas pequenas coisas. Um desejo pode estar perto.|Um bom momento para apreciar o que conseguiu, sem gastar a mais.|Saboreie o dia, sem pedir já o seguinte.
carta-dez-de-copas|Harmonia em casa e coração tranquilo. A família, a de sangue ou a escolhida, é o centro do dia.|O equilíbrio entre trabalho e casa vale tanto como um aumento.|Jante sem telemóvel na mesa.
carta-valete-de-copas|Uma mensagem carinhosa ou uma surpresa pode adoçar o dia. Deixe a imaginação falar.|Uma ideia criativa merece ser ouvida, mesmo que pareça ingénua.|Responda com ternura.
carta-cavaleiro-de-copas|Romantismo e boas maneiras. O dia convida a ir ao encontro de alguém.|Uma proposta chega bem apresentada. Veja também o que traz por dentro.|Cumpra aquilo que promete.
carta-rainha-de-copas|A sensibilidade está à flor da pele e ajuda a compreender os outros.|A sua capacidade de ouvir resolve um mal-entendido.|Cuide, mas não se esqueça de si.
carta-rei-de-copas|Maturidade nas emoções. Hoje consegue acalmar o que à volta está agitado.|Negoceie com serenidade. A confiança vale mais do que a pressão.|Sinta tudo e decida com calma.
carta-as-de-espadas|Uma ideia clara corta a confusão. A verdade, dita com respeito, liberta.|Bom dia para decidir, escrever e pôr condições por escrito.|Diga o essencial em poucas palavras.
carta-dois-de-espadas|Está entre duas opções e prefere não olhar. Falta talvez uma informação.|Adie a assinatura até ter os dados todos.|Faça a pergunta que anda a evitar.
carta-tres-de-espadas|Uma palavra pode magoar ou trazer ao de cima uma dor antiga. Trate-a com cuidado.|Uma crítica pode custar, mas traz algo útil. Fique com essa parte.|Deixe sair o que sente, junto de quem o escuta.
carta-quatro-de-espadas|O dia pede descanso. Parar agora evita parar à força mais tarde.|Faça só o necessário e deixe as decisões pesadas para depois.|Durma mais cedo hoje.
carta-cinco-de-espadas|Há discussões que se ganham e não valem a pena. Pense no que fica depois.|Evite disputas por orgulho. Nem toda a provocação merece resposta.|Prefira a paz a ter a última palavra.
carta-seis-de-espadas|Aos poucos, a água fica mais calma. Está a sair de uma fase difícil.|Uma mudança de lugar, de método ou de equipa traz alívio.|Leve consigo só o que precisa.
carta-sete-de-espadas|Nem todos mostram o jogo todo. Observe antes de confiar um segredo.|Proteja senhas, documentos e ideias. Confirme o que lhe prometem.|Seja discreto, mas não deixe de ser honesto.
carta-oito-de-espadas|Sente-se sem saída, mas as cordas estão mais soltas do que parece.|Um bloqueio resolve-se ao pedir ajuda ou ao mudar a pergunta.|Procure uma coisa que pode fazer hoje.
carta-nove-de-espadas|As preocupações crescem durante a noite. De dia, o tamanho delas é outro.|Escreva o que o aflige e trate de um ponto de cada vez.|Fale com alguém de confiança sobre o que lhe tira o sono.
carta-dez-de-espadas|Chega ao fim algo que já pesava. O pior passou e o dia volta a nascer.|Encerre um assunto que só consome tempo e recomece limpo.|Aceite o fim e descanse.
carta-valete-de-espadas|Mente atenta e muitas perguntas. Cuidado com os boatos.|Estude, investigue e tire dúvidas antes de falar em reunião.|Confirme a notícia antes de a passar.
carta-cavaleiro-de-espadas|Vontade de resolver tudo já. A rapidez ajuda, a brusquidão não.|Pode avançar depressa num assunto, se medir as palavras.|Releia a mensagem antes de a mandar.
carta-rainha-de-espadas|Clareza e independência. Hoje vê as coisas como elas são.|Ponha limites com educação e deixe tudo por escrito.|Seja direto, sem perder a delicadeza.
carta-rei-de-espadas|Razão, ética e palavra certa. Um dia para decidir com a cabeça fria.|Assuntos legais e técnicos pedem rigor e um bom conselho profissional.|Decida pelos factos e não pelo humor.
carta-as-de-ouros|Uma semente concreta cai em boa terra. O começo é pequeno, mas tem raiz.|Pode surgir uma oportunidade ligada a trabalho ou a poupança. Analise-a bem.|Plante hoje o que quer colher mais tarde.
carta-dois-de-ouros|Muitas coisas no ar ao mesmo tempo. O segredo está no ritmo.|Equilibre entradas e saídas e não conte com dinheiro que ainda não chegou.|Faça uma lista e risque uma tarefa de cada vez.
carta-tres-de-ouros|Trabalho bem feito e em boa companhia. Cada um traz a sua parte.|A sua qualidade é notada. Peça opinião a quem percebe do assunto.|Cuide dos pormenores.
carta-quatro-de-ouros|A segurança faz falta, mas a mão muito fechada também não recebe.|Poupe com objetivo. Gastar por medo ou guardar por medo dá no mesmo.|Solte um pouco o controlo.
carta-cinco-de-ouros|Pode sentir falta de apoio. A ajuda existe, às vezes basta bater à porta.|Reveja despesas e procure informação sobre os apoios que existem.|Peça ajuda sem vergonha.
carta-seis-de-ouros|Dar e receber na mesma medida. Um gesto generoso volta de outra forma.|Pagamentos, empréstimos e favores pedem contas claras.|Ajude alguém, sem esperar troco.
carta-sete-de-ouros|O que semeou cresce devagar. É tempo de olhar, regar e esperar.|Avalie o que rende e o que só gasta. Ajuste sem arrancar a planta.|Tenha paciência com o seu próprio ritmo.
carta-oito-de-ouros|Dedicação e prática. O dia rende a quem põe as mãos na obra.|Aperfeiçoe uma tarefa ou aprenda uma técnica. O esforço de hoje fica consigo.|Faça bem feito, mesmo que ninguém esteja a ver.
carta-nove-de-ouros|Conforto conquistado por si. Aproveite o que construiu, sem culpa.|Boa altura para cuidar das poupanças e dar valor à sua autonomia.|Ofereça-se um pequeno prazer.
carta-dez-de-ouros|Família, raízes e segurança. O que se constrói em conjunto dura mais.|Assuntos de casa, património ou herança pedem conversa franca e papéis em ordem.|Pense no que quer deixar aos seus.
carta-valete-de-ouros|Vontade de aprender e de começar com os pés na terra.|Uma proposta, um estudo ou uma pequena poupança merece atenção.|Dê um passo prático, por pequeno que seja.
carta-cavaleiro-de-ouros|Devagar e bem. Hoje a constância vale mais do que a velocidade.|A rotina dá resultado. Cumpra o combinado e acabe o que começou.|Não salte etapas.
carta-rainha-de-ouros|Casa cuidada, corpo cuidado, coração mais leve. O dia favorece o que é simples e bom.|Gere bem o que tem. Um ajuste no orçamento dá folga.|Cozinhe ou arranje algo com as suas mãos.
carta-rei-de-ouros|Estabilidade e bom senso. A sua experiência é um porto seguro.|Dia para pensar nos negócios a longo prazo, com prudência.|Partilhe o que sabe com quem está a começar.
"""
