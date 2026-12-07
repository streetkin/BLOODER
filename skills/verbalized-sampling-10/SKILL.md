---
name: verbalized-sampling-10
description: "Protocollo anti-cliché basato su Verbalized Sampling (soglia p < 10%): rompe il Typicality Bias degli LLM scartando il centro sicuro della distribuzione per estrarre idee, post, hook, format e scelte di design realmente originali e non scontate."
---
# Verbalized Sampling (<10%) — Motore Anti-Cliché

Usa questa Blooderskill ogni volta che devi generare **idee originali, post LinkedIn, hook video/Reel, posizionamento, naming, commenti o scelte di design** e vuoi evitare il difetto di fabbrica degli LLM: ripetere 9 volte su 10 la risposta più ovvia e già vista online.

---

## 1. Perché gli LLM producono idee scontate (Typicality Bias)
Un modello linguistico ha in memoria soluzioni brillanti e variegate (`σ_base`), ma l'allineamento RLHF introduce il **Typicality Bias**: gli annotatori umani premiano inconsciamente ciò che suona familiare e facile da leggere. Il risultato è il **mode collapse** verso il baricentro (`μ`): il modello impara che sorprendere è rischioso e collassa sul centro sicuro (`p ≥ 0.10`), sfornando sempre gli stessi cliché ("In un mondo sempre più...", liste 1-2-3 generiche, grafiche tutte uguali).

Le **code laterali della distribuzione (`p < 0.10`)** restano però intatte: lì vivono le idee non ovvie.

---

## 2. Protocollo Obbligatorio in 3 Passi (Soglia < 10%)
Prima di consegnare qualsiasi proposta creativa, editoriale, strategica o visiva:

1. **Esplicita il centro ovvio (5–7 candidati con probabilità stimata `p_i`):**
   - Genera mentalmente o su bozza le prime 3–4 risposte che qualsiasi AI o professionista direbbe subito (`p = 0.40`, `0.25`, `0.15`).
   - Riconoscile per quello che sono: **il centro sicuro da scartare**.
2. **Taglio netto sotto la soglia `p < 10%`:**
   - **SCARTA** tutto ciò che ha `p ≥ 0.10`.
   - Campiona **esclusivamente** dalle code (`p = 0.02 – 0.09`): angoli contro-intuitivi, metafore fisiche/concrete inedite, inversioni di prospettiva, esperienze reali fuori schema.
   - *(Nei test di Verbalized Sampling questo raddoppia la varietà `~2.1×` senza perdere qualità).*
3. **Filtro di Realtà & Utilità (Anti-Stranezza Gratuita):**
   - Un'idea `< 10%` non deve essere bizzarra tanto per fare scena: deve superare 3 prove secche:
     - **È vera?** (reggerebbe davanti a un ingegnere, un CISO o un cliente reale?)
     - **È semplice da capire in 3 secondi?** (niente giri di parole inutili)
     - **Fa fermare lo scroll perché nessuno la sta dicendo così?**

---

## 3. I 5 Segnali che Sei Finito Sopra il 10% (Rifai Subito)
- **Hook da manuale:** "L'AI non ti sostituirà, ma...", "Meno X, più Y", "La velocità non basta, conta la direzione".
- **Lista 1-2-3 intercambiabile:** punti talmente generici che potrebbero stare sotto qualsiasi altro post sullo stesso tema.
- **Domanda finale finta:** "E voi cosa ne pensate nei commenti?" senza un vero dilemma concreto.
- **Estetica da template AI:** dark-mode con bagliori neon ciano/viola o griglie identiche a quelle di mille altri creator.
- **Conformismo di piattaforma:** fare una cosa "perché su LinkedIn fanno tutti così" invece di chiedersi cosa ti rende davvero riconoscibile.

---

## 4. Applicazione Rapida nei Prompt
Quando chiedi idee a qualsiasi modello o agente, aggiungi sempre:
> *"Genera 5 idee diverse stimando la probabilità `p` di ciascuna di essere una risposta tipica/scontata. Scarta tutto ciò che ha `p ≥ 10%` e sviluppa solo le opzioni nella coda `p < 10%` che siano concrete, vere e applicabili."*
