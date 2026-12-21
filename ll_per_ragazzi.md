# Corso LLM from scratch per ragazzi

Un corso web, gratuito, che insegna ai ragazzi delle superiori
come funzionano i Large Language Models, facendoglieli **costruire** pezzo per
pezzo attraverso giochi visuali, senza scrivere codice.

## 1. Obiettivi

**Obiettivo principale:** alfabetizzazione sull'intelligenza artificiale.
Il ragazzo capisce come funzionano i sistemi di IA e acquisisce le basi per
diventare, in futuro, un esperto attraverso un percorso specifico.

Alla fine del corso il ragazzo sa:

- spiegare a un amico, con parole sue, come un LLM sceglie la parola successiva;
- comprendere il vocabolario specifico del settore, termini come: token, embeddings, attention, cross-attention, multi head attention, back propagation, feed forward, mixture of expert, open weight, sparse and dense models...
- capire perché un LLM sbaglia o inventa (allucinazioni) e quali sono i suoi limiti;
- usare gli LLM in modo consapevole ed efficace;
- orientarsi su cosa studiare per approfondire in modo tecnico (università,
  programmazione, corsi avanzati).

## 2. Pubblico

- **Età:** scuola superiore, 14–19 anni. Gli adulti non sono il bersaglio del design.
- **Contesto d'uso:** da soli, a casa, al massimo con un genitore interessato.
  Nessun insegnante: la motivazione deve venire dal corso stesso, quindi
  **la parte di gioco è centrale, non un accessorio**.
- **Prerequisiti matematici:** aritmetica, piano cartesiano, algebra di base
  (equazioni semplici). Se il ragazzo ha lacune, il corso offre **ripassi
  brevi e semplici**, ispirati a siti già esistenti per questa fascia d'età.
- **Programmazione:** nessuna. Niente codice, né obbligatorio né facoltativo.

## 3. Matematica: cosa spiegare e cosa evitare

**Da spiegare nel corso:**

- vettori (lista di numeri, freccia, punto nello spazio);
- somiglianza tra vettori (prodotto scalare in modo intuitivo);
- matrici e operazioni tra matrici (somma e prodotto).

**Da evitare, sostituendoli con una spiegazione intuitiva:**

- il concetto di derivata e il calcolo della backpropagation.
  L'addestramento si spiega con la metafora della "discesa dalla collina al
  buio" o delle "manopole da aggiustare"; della backpropagation resta solo
  l'idea (l'errore viaggia all'indietro e ogni manopola riceve la sua parte
  di colpa), così il ragazzo riconosce il termine;
- la formula della SoftMax con l'esponenziale. Se ne spiegano solo le
  proprietà: trasforma punteggi in probabilità, tutte positive, che sommano a
  1, e il più alto "vince" di più.

## 4. Filo conduttore: costruire un mini-modello

"From scratch" significa che il ragazzo **costruisce davvero** un mini
modello linguistico nel browser, a **blocchi visuali**, senza codice.
Ogni modulo aggiunge un pezzo; alla fine il modello genera testo.

Esempio di progressione:

1. un modello che prevede la lettera successiva contando le coppie di lettere;
2. un tokenizzatore che spezza il testo;
3. una tabella di embedding;
4. un blocco di attenzione, poi con più teste;
5. la codifica della posizione;
6. la scelta della parola con la temperatura;
7. l'assemblaggio dei blocchi e l'addestramento, con il modello che migliora
   davanti agli occhi del ragazzo.

## 5. Scaletta degli argomenti

Ordinata in modo che ogni modulo usi solo cose già viste. Tra parentesi
quadre ci sono i termini del glossario (obiettivo "vocabolario") che il
modulo introduce.

**Parte 0: Cassetta degli attrezzi matematici**

0. **Vettori:** una lista di numeri vista come freccia o punto. Lunghezza e direzione.
1. **Somiglianza tra vettori:** il prodotto scalare come "quanto due frecce
   puntano nella stessa direzione".
2. **Matrici:** una tabella di numeri che trasforma un vettore. Somma e prodotto.

**Parte 1: Dal testo ai numeri**

3. **Cos'è un modello linguistico:** il gioco di "indovina la parola
   successiva". Il completamento automatico del telefono come punto di
   partenza. [LLM, parametri]
4. **Token:** come si spezza il testo e perché non si usano lettere né parole
   intere. [token, tokenizer, vocabolario]
5. **Embedding:** ogni token diventa un vettore, le parole simili stanno
   vicine, l'aritmetica delle parole (re − uomo + donna ≈ regina). [embedding]

**Parte 2: Come "pensa" un Transformer**

6. **Contesto e attenzione:** ogni parola "guarda" le altre per capire il
   proprio significato ("pesca" il frutto o lo sport?). Domande, chiavi e
   valori in modo intuitivo. Più "teste" che guardano cose diverse
   (una la grammatica, una il significato…). [attention, self-attention,
   query/key/value, multi-head attention]
7. **Ordine delle parole:** "il cane morde l'uomo" ≠ "l'uomo morde il cane",
   cioè la codifica della posizione. [positional encoding]
8. **Dalle probabilità alla parola:** punteggi, probabilità (SoftMax
   intuitiva), scelta, temperatura e casualità. [softmax, temperatura, sampling]
9. **Il Transformer completo:** blocchi impilati (attenzione + rete che
   rielabora ogni parola da sola) ripetuti molte volte. Visione d'insieme.
   [Transformer, layer, feed-forward]
10. **Encoder, decoder e traduzione:** un modello che "legge" una frase e uno
    che "scrive" la traduzione guardando la frase letta. Perché i chatbot di
    oggi usano solo la parte che scrive. [encoder, decoder, cross-attention]

**Parte 3: Come impara**

11. **Addestramento:** errore → correzione dei parametri → di nuovo
    (metafora della collina). L'errore "viaggia all'indietro" e ogni manopola
    riceve la sua parte di colpa, senza derivate. [loss, addestramento,
    backpropagation, gradient descent]
12. **Scala:** dati, parametri, calcolo. Perché "più grande" ha funzionato e
    quanto costa (energia, GPU). [GPU, dataset, scaling]
13. **Il panorama dei modelli:** modelli chiusi e modelli con i pesi
    pubblici; modelli che usano tutti i parametri a ogni parola e modelli che
    ne attivano solo una parte, scegliendo gli "esperti" giusti. [open weight,
    modelli dense e sparse, mixture of experts]
14. **Da modello ad assistente:** pre-addestramento → istruzioni → feedback
    umano. [pre-training, fine-tuning, RLHF]

**Parte 4: Usare gli LLM con la testa**

15. **Allucinazioni e limiti:** perché inventa, perché sbaglia a contare le
    lettere, cosa "sa" e cosa no. [allucinazione, finestra di contesto]
16. **Strumenti:** ricerca, RAG e agenti in modo intuitivo. [RAG, agente, tool]
17. **Usare l'IA in modo efficace:**
    - dare contesto e ruolo ("sono uno studente di 3ª superiore, spiegami…");
    - chiedere un formato preciso (elenco, tabella, lunghezza);
    - dividere un compito grande in passi;
    - iterare: correggere, chiedere chiarimenti, "rifallo più semplice";
    - verificare: chiedere le fonti, controllare, diffidare di numeri e citazioni;
    - usarla per imparare (spiegami, interrogami, trova l'errore) e non per copiare;
    - cosa non condividere (dati personali, foto, password). [prompt]
18. **Bias, privacy, uso responsabile:** a scuola, sui social, nel lavoro futuro. [bias]
19. **E dopo?** Il percorso per diventare esperti: cosa studiare e dove.

**Fuori ambito (di proposito):** RNN e LSTM, word2vec nei dettagli,
derivate e il calcolo della backpropagation (resta solo l'idea), la formula
della SoftMax, le architetture storiche, qualsiasi codice.

## 6. Gamification

- **Ogni argomento ha un gioco non banale** che lo spiega.
- **Tipi di gioco:**
  - puzzle e rompicapo: livelli con un obiettivo, per esempio "disponi le
    parole nello spazio in modo che le simili siano vicine";
  - quiz di ripasso, **senza limiti di tempo**: non conta quanto ci mette
    il ragazzo, conta che risponda;
  - storia o missione che lega i moduli: **facoltativa**.
- **Il punteggio premia:**
  - correttezza (puzzle risolti, risposte giuste);
  - completamento (moduli finiti, livelli sbloccati, pezzi del mini-modello costruiti);
  - costanza (giorni consecutivi di studio, le "streak").
- **Classifica:** sia **globale** sia **fra amici** (invito tramite codice).
- **Privacy in classifica:** solo soprannomi, nessun nome reale né foto.
  Filtro automatico dei soprannomi offensivi.
- **Glossario da collezionare:** ogni termine tecnico (token, embedding,
  multi-head attention, mixture of experts…) si sblocca come una "carta"
  quando il ragazzo supera il gioco che lo spiega. Serve all'obiettivo
  "vocabolario" e dà un motivo in più per completare.

## 7. Esperienza e stile

- Tutto **visuale**, semplificato e non tecnico, per non spaventare.
- **Sessioni di 15–20 minuti**; il corso completo si fa **al proprio ritmo**,
  senza scadenze.
- **Si gioca senza account.** La registrazione (anche solo con un soprannome)
  serve per salvare i progressi su più dispositivi e comparire in classifica.

## 8. Requisiti tecnici

- **Sito web, prima lo smartphone:** progettato per il touch su schermo
  piccolo, con PC e tablet supportati.
- **Lingua:** italiano al lancio. Sito predisposto da subito per più lingue
  (testi fuori dal codice), con l'inglese in seguito.
- **Privacy (minorenni):** dati minimi (soprannome, progressi), nessun dato
  personale obbligatorio. In Italia dai 14 anni il ragazzo può dare da solo il
  consenso al trattamento dei dati (GDPR, art. 8; D.Lgs. 101/2018).
- **Hosting:** in locale durante lo sviluppo; pubblicazione sul web solo
  quando il prodotto ha senso.
- **Budget:** fino a 200–300 € al mese, per l'assistenza AI alla
  programmazione e per l'hosting.

## 9. Progetto

- **Licenza:** codice chiuso (closed source). Il corso è di libero utilizzo
  e gratuito per i ragazzi, ma il codice non viene distribuito. Progetto
  personale e divulgativo.
- **Team:** una persona (con Claude Code), competenze molto alte nello
  sviluppo frontend e backend, buone nel design, esperienza didattica con
  adulti (corsi sulle architetture enterprise backend), meno con ragazzi.
- **Tempo disponibile:** circa 4 ore a settimana, in parallelo allo studio del
  corso CME295.

## 10. Domande aperte

- Idee concrete di gioco per ogni modulo (da definire; Claude può proporne).
- Nome del corso e personaggio o storia, se si decide di usarla.
- Come verificare con ragazzi veri che i giochi funzionano (test con 2–3
  ragazzi prima del lancio?).


## 11. Analisi del progetto

Risposte alle domande iniziali, scritte dopo aver fissato i requisiti
delle sezioni 1–10 (dicembre 2026).

### 11.1 Selezione degli argomenti

**Criteri usati per la scaletta (sezione 5):**

1. **Serve oggi:** spiega qualcosa che c'è dentro gli LLM attuali (decoder
   Transformer, embedding, attenzione, addestramento su larga scala,
   allineamento). Le RNN e le LSTM restano fuori: sono storia.
2. **Serve all'obiettivo:** ogni modulo copre un obiettivo della sezione 1
   (capire, vocabolario, limiti, uso efficace, orientamento).
3. **Spiegabile senza derivate:** se un argomento richiede il calcolo, se ne
   tiene solo l'idea e il nome (backpropagation, SoftMax).
4. **Costruibile:** se possibile, l'argomento diventa un pezzo del mini-modello.

**Priorità di realizzazione (tre ondate):**

| Ondata | Moduli | Perché |
| --- | --- | --- |
| **1. MVP** | 0 Vettori, 1 Somiglianza, 3 Modello linguistico, 4 Token, 5 Embedding, 6 Attenzione, 8 Probabilità, 15 Allucinazioni, 17 Uso efficace | Il cuore: dal testo ai numeri fino alla parola scelta, più le due cose più utili da subito per un ragazzo (limiti e uso efficace). Il mini-modello genera già testo (senza addestramento visibile). |
| **2. Modello completo** | 2 Matrici, 7 Posizione, 9 Transformer completo, 11 Addestramento | Completa il mini-modello: il ragazzo lo assembla e lo vede imparare. |
| **3. Panorama** | 10 Encoder/decoder, 12 Scala, 13 Panorama dei modelli, 14 Da modello ad assistente, 16 Strumenti, 18 Bias e privacy, 19 E dopo? | Vocabolario avanzato, contesto e orientamento. Moduli più "leggeri" da realizzare (meno gioco, più quiz e carte del glossario). |

**Impatto del nuovo obiettivo "vocabolario":** aggiunge il modulo 10
(encoder, decoder, cross-attention) e il modulo 13 (open weight, dense e
sparse, mixture of experts), allarga i moduli 6, 9 e 11, e introduce il
glossario da collezionare. Il corso passa da 18 a 20 moduli. Entrambi i moduli nuovi stanno nell'ondata 3, quindi non ritardano
l'MVP. Il termine "cross-attention" ha senso solo spiegando i modelli
encoder-decoder, che gli assistenti di oggi non usano: per questo è un modulo
a parte e non un pezzo del mini-modello.

### 11.2 Fattibilità

**Giudizio: fattibile dal punto di vista tecnico, a rischio per il tempo.**

**Cosa gioca a favore:**

- competenze di sviluppo molto alte e buone di design: la parte di
  programmazione non è il collo di bottiglia, soprattutto con Claude Code;
- il budget (200–300 € al mese) copre con margine un abbonamento per
  l'assistenza AI e l'hosting di un sito piccolo; all'inizio l'hosting è
  locale e costa zero;
- il mini-modello è realistico: un Transformer di poche migliaia di
  parametri, a livello di lettere, si addestra in pochi secondi o minuti nel
  browser, anche su smartphone. Esistono strumenti simili già funzionanti
  (Transformer Explainer fa girare GPT-2 nel browser).

**Rischi principali, in ordine di gravità:**

1. **Tempo.** 4 ore a settimana, condivise con lo studio di CME295, sono poche
   per 20 moduli con un gioco ciascuno. Il rischio vero è
   perdere slancio prima di avere qualcosa da mostrare. Rimedio: MVP piccolo,
   pubblicato presto.
2. **Progettare i giochi.** È la parte più difficile e meno delegabile: un
   gioco "non banale" che insegna davvero un concetto richiede prove e
   iterazioni. La didattica per ragazzi è l'area in cui hai meno esperienza.
   Rimedio: test con 2–3 ragazzi già dal primo modulo, non solo prima del
   lancio.
3. **Raggiungere i ragazzi.** Il corso si fa da casa, senza la scuola come
   canale. Senza budget di marketing un ragazzo deve trovarlo da solo, e i
   corsi online seguiti da soli hanno di solito tassi di completamento bassi.
   La gamification aiuta a restare, non a farsi trovare. Rimedio: anche se il
   design non è per la classe, rendere il corso facile da consigliare per un
   insegnante (link a un singolo modulo, nessun account obbligatorio).
4. **Sostenibilità.** Una sola persona, codice chiuso e niente entrate: se tu
   ti fermi, il progetto si ferma. È una scelta legittima, ma va saputa.
5. **Obsolescenza.** Il settore cambia in fretta (per esempio la diffusione
   della mixture of experts). Rimedio: le Parti 0–3 sono stabili; tenere i
   dettagli "di attualità" nel modulo 13 e nel glossario, facili da
   aggiornare.
6. **Minorenni e classifica.** Servono un filtro sui soprannomi e un modo per
   segnalare abusi. Va bene il consenso dai 14 anni, ma serve comunque
   un'informativa privacy scritta in modo chiaro per ragazzi.

### 11.3 Utilità e confronto con il mercato

**Cosa esiste già (verificato a dicembre 2026):**

| Progetto | Cosa fa bene | Cosa manca rispetto a questo corso |
| --- | --- | --- |
| Code.org, *Exploring Generative AI* | Curricolo per le superiori su reti neurali, embedding e addestramento degli LLM, con un laboratorio di chatbot | In inglese, pensato per la classe con insegnante, poca gamification |
| Brilliant, *How AI Works* | 31 lezioni interattive: parola successiva, token, temperatura | A pagamento, in inglese, per adulti |
| AI for Education, *GenAI Literacy 101* | Versione per 13–18 anni, gratuita, circa 90 minuti | Alfabetizzazione generale, non il funzionamento interno |
| MIT PLIX, *LLM Algorithm Arcade* | Gioco di gruppo sulla parola successiva e i vettori | Attività dal vivo, non un corso online |
| Transformer Explainer, LLM Visualization (Bycroft) | Visualizzazioni interattive eccellenti di un vero Transformer | Per studenti universitari o adulti, nessun percorso né gioco |
| In italiano: Focus MYIA, Ambizione Italia (Microsoft e Fondazione Mondo Digitale), AI Girls, Elements of AI | Corsi su IA generativa, prompt e uso critico | Nessuno spiega come funziona un LLM dentro, né lo fa costruire |

**Lo spazio libero:** non ho trovato nessun corso che metta insieme
**italiano + superiori + funzionamento interno degli LLM + gioco + costruire
il proprio modello**. Ogni progetto esistente ne copre due o tre. Il "costruisci
il tuo mini-modello" è il vero elemento distintivo: Transformer Explainer
mostra un modello, questo corso lo fa assemblare.

**Giudizio sull'utilità:**

- **Alta per chi lo usa:** l'alfabetizzazione sull'IA è un bisogno reale e
  riconosciuto (l'AI Act europeo, art. 4, chiede già alle organizzazioni che
  usano l'IA di garantire l'alfabetizzazione del proprio personale), e in italiano manca un contenuto di questo livello per ragazzi.
- **Pubblico di partenza ristretto:** ragazzi di 14–19 anni abbastanza curiosi
  da studiare da soli come funziona un LLM. Il pubblico c'è, ma è una nicchia;
  il punto critico è la distribuzione (rischio 3), non la qualità.
- **Rischio di sovrapposizione basso nel breve:** i grandi attori lavorano in
  inglese e per la classe. Un attore grande potrebbe localizzare in italiano
  (Code.org collabora già in Italia con Programma il Futuro): è un motivo in
  più per puntare sul gioco e sul mini-modello, più difficili da copiare.

**Fonti per 11.3:**
[Code.org Exploring Generative AI](https://code.org/curriculum/generative-ai),
[Brilliant How AI Works](https://brilliant.org/courses/how-llms-work/),
[AI for Education GenAI Literacy 101](https://www.aiforeducation.io/student-course-v2-1),
[MIT PLIX LLM Algorithm Arcade](https://plix.mit.edu/activities/activity-guides/llm-algorithm-arcade),
[Transformer Explainer](https://github.com/poloclub/transformer-explainer),
[Focus MYIA](https://www.focus.it/tecnologia/innovazione/myia-corso-studenti-ia-focus),
[Ambizione Italia per la Scuola](https://www.orizzontescuola.it/competenze-digitali-corsi-online-gratuiti-per-docenti-e-studenti/),
[AI Girls](https://www.milanofinanza.it/news/ragazze-a-scuola-di-ia-202411272158163202).
