<div align="center">
  <img src="static/hero-banner.svg" alt="Blooder — Libreria Aperta Skill, Strumenti &amp; Blooderskills" width="100%" />

  <br />

  <img src="https://img.shields.io/badge/Libreria_Skill-21_attive-ff1236?style=for-the-badge&labelColor=140407" alt="Skill attive" />
  <img src="https://img.shields.io/badge/Strumenti-14_attivi-ff1236?style=for-the-badge&labelColor=140407" alt="Strumenti attivi" />
  <img src="https://img.shields.io/badge/Blooderskills-8_moduli-10b981?style=for-the-badge&labelColor=140407" alt="Blooderskills" />
  <img src="https://img.shields.io/badge/Licenza-MIT-fbeef0?style=for-the-badge&labelColor=140407" alt="MIT License" />
  <img src="https://img.shields.io/badge/Python-3.10+-ff4d63?style=for-the-badge&labelColor=140407" alt="Python 3.10+" />
</div>

---

## Cos'è Blooder

**Blooder** è una libreria interattiva locale e open-source dal design **Red Matrix** progettata per raccogliere, filtrare e potenziare il meglio dell'ecosistema per **Agenti AI e sviluppo moderno**, senza dipendere da database cloud esterni o dipendenze pesanti.

L'architettura è divisa in **tre reparti complementari**:

1. **Libreria Skill** — Selezione ragionata delle migliori skill open-source per agenti AI, spiegate senza gergo inutile, con pro, contro onesti e risparmio reale.
2. **Strumenti** — Utility operative e CLI ad alto impatto per automatizzare desktop, API, sicurezza e mobile.
3. **Blooderskills** — Il laboratorio originale di **Blooder**: moduli specialistici verticali (*"il pezzo in più"*) costruiti per settore piattaforma (Fatturazione, Vendita, Guide, Automazione), collaudati sul campo ed esportati automaticamente in [`skills/`](skills/) per l'installazione diretta.

---

## Blooderskills pubblicate (Moduli originali)

Installa qualsiasi modulo originale **Blooderskill** direttamente nel tuo agente AI con:

```bash
npx skills add streetkin/BLOODER --skill <nome-skill>
```

| Modulo | Settore Piattaforma | Potenzia | Stato | Descrizione |
| :--- | :--- | :--- | :--- | :--- |
| **[`Verbalized Sampling (<10%)`](skills/verbalized-sampling-10/SKILL.md)** | `Strategia & Creatività AI` | sepia, li-post, noir-hook-studio, frontend-design | Collaudata | Motore anti-cliché basato su Verbalized Sampling (p < 10%): rompe il Typicality Bias degli LLM scartando il centro ovvio per estrarre idee, post, format e design originali. |
| **[`Editorial Motion 2D`](skills/editorial-motion-2d/SKILL.md)** | `Video & Motion` | motionmaxxing, sound-design, sepia | Collaudata | Regia video explainer 2D vettoriale stile Vox/Linear: camera ferma zero tremolio, sfondi dark/crema a griglia, metafore SVG animate, micro-SFX e voce eleven_v4. |
| **[`Noir Hook Studio (4-Second Engine)`](skills/noir-hook-studio/SKILL.md)** | `Contenuti, Personal Branding & Video` | blooder-reel-kit, li-post, li-human, sepia, marketing-psychology | Collaudata | Motore editoriale Dark Noir e Regola dei 4 Secondi: da 1 fatto reale genera Post LinkedIn (ore 15:00) + Storyboard Reel 9:16 pronti. |
| **[`Meta & Design Creative Studio`](skills/meta-creative-studio/SKILL.md)** | `Marketing, Design & Meta Ads` | ui-ux-pro-max, 21st-dev, scroll-cinema-web, anatomy, motionmaxxing, marketing-psychology, cro, sepia | Collaudata | Dal brief zero-file a idee creative, design Claude (post/siti Lovable & WordPress) e setup completo Meta Ads |
| **[`blooder-reel-kit`](skills/blooder-reel-kit/SKILL.md)** | `Video & Media` | motionmaxxing, sound-design, sepia | Collaudata | Kit visivo 9:16 vettoriale Red Matrix con camera 3D continua, sottotitoli WordBoundary e suoni CC0 gratuiti da Openverse API. |
| **[`Service-as-a-Software Italia`](skills/service-as-software-it/SKILL.md)** | `Strategia Business, Prezzi & Servizi AI (Italia)` | Founder, Sepia, Marketing Psychology | Collaudata | Calcola al centesimo (con tasse e INPS reali italiani) quando conviene vendere il Servizio Finito erogato con l'AI invece del classico abbonamento SaaS da 39€/mese. |
| **[`Scroll Cinema Web`](skills/scroll-cinema-web/SKILL.md)** | `Web Design & Landing Page Cinematografiche` | motionmaxxing, Anatomy, Marketing Psychology, Sepia | Collaudata | Trasforma un breve video AI in un sito web interattivo a 60fps controllato dallo scroll del mouse (stile Apple) con taglio automatico WebP Desktop/Mobile. |
| **[`FatturaPA X-Ray`](skills/fatturapa-xray/SKILL.md)** | `Fatturazione & Fisco Italia` | Founder, Anatomy, Teach | Collaudata | Raggi X per Fatture Elettroniche Italiane (.xml e .xml.p7m): scova rincari nascosti dei fornitori, blocca gli scarti SdI e calcola il netto vero tolte IVA e tasse. |

---

## Libreria Skill (21 selezionate)

| Skill | Categoria | Cosa fa in una riga |
| :--- | :--- | :--- |
| **[Trail of Bits Security Skills](https://github.com/trailofbits/skills)** | `Sicurezza & Audit` | La suite ufficiale di skill di sicurezza di Trail of Bits per audit del codice, analisi differenziale, supply-chain e rilevamento falsi positivi senza Docker. |
| **[Career-Ops](https://github.com/career-ops-hq/career-ops)** | `Carriera & Personal Branding` | Assistente AI locale per ricerca lavoro: valuta gli annunci da 1 a 5 sul tuo CV, adatta il curriculum ATS e prepara le risposte. |
| **[LinkedIn Agent Skill (11 Skill)](https://github.com/Jakeschincariol/linkedin-agent-skill)** | `Marketing & Conversioni` | 11 skill gratuite per gestire LinkedIn: ottimizzazione profilo, piano settimanale, post con 21 hook e commenti. |
| **[SkillSpector (NVIDIA)](https://github.com/NVIDIA/SkillSpector)** | `Sicurezza & Audit` | Scanner open-source di NVIDIA che controlla skill AI, plugin e server MCP prima che tocchino il tuo PC. |
| **[CLI-Anything](https://github.com/HKUDS/CLI-Anything)** | `Agenti AI & Automazione` | Trasforma qualsiasi software desktop o repository in una CLI con output JSON e SKILL.md pronto per l'agente, senza dover installare un server MCP per ogni app. |
| **[i-have-adhd (Formato QA Diretto)](https://github.com/ayghri/i-have-adhd)** | `Qualità Codice & Regole` | Impone agli agenti di Controllo Qualità e revisione di andare dritti all’errore, alla riga esatta e al comando di verifica, tagliando zero chiacchiere. |
| **[motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing)** | `Video & Media` | Trasforma un sito o un brand in video promozionali animati da vero motion designer in locale (HTML + GSAP + FFmpeg), eliminando le slide piatte da AI. |
| **[Strix](https://github.com/usestrix/strix)** | `Sicurezza & Audit` | Hacker etico AI autonomo che attacca dinamicamente la tua app, scarta i falsi allarmi con prove reali e scrive già la patch di codice. |
| **[Understand Anything](https://github.com/Egonex-AI/Understand-Anything)** | `Qualità Codice & Regole` | Trasforma qualsiasi codebase (anche da 200.000 righe senza documentazione) in una mappa visiva interattiva con analisi d’impatto modifiche. |
| **[Billion Context](https://github.com/ranxianglei/billion-context)** | `Agenti AI & Automazione` | Comprime la memoria delle sessioni di coding riducendo di 5 volte i token, così l’agente lavora per giorni senza perdere il filo. |
| **[Claude Video (/watch)](https://github.com/bradautomates/claude-video)** | `Video & Media` | Permette al tuo agente AI di guardare qualsiasi video o tutorial estraendo fotogrammi chiave e parlato sincronizzati. |
| **[Founder](https://github.com/Jakeschincariol/founder-skill)** | `Business & Strategia` | 11 skill gratuite che mettono alla prova la tua idea di business con un CFO virtuale e 100 clienti simulati prima di investirci un solo euro. |
| **[Andrej Karpathy Skills](https://github.com/multica-ai/andrej-karpathy-skills)** | `Qualità Codice & Regole` | Il file di 65 righe con le 4 regole ferree di Andrej Karpathy che impedisce all'AI di complicare il codice o rompere file che non doveva toccare. |
| **[Sepia](https://github.com/Nanako0129/sepia)** | `Marketing & Conversioni` | Elimina l'effetto 'testo scritto da un robot' correggendo la struttura profonda delle frasi secondo lo studio StoryScope di Google DeepMind. |
| **[Rune](https://github.com/anomalyco/rune)** | `Desktop & UI Nativa` | Framework Rust + GPU per creare programmi Desktop leggerissimi (Windows, Mac, Linux) che il tuo agente AI può vedere, cliccare e testare da solo. |
| **[Anatomy](https://github.com/wheresryan22/anatomy)** | `Guide & Documentazione` | Costruisce illustrazioni tecniche interattive e diagrammi animati (in SVG e WebGL) per far capire visivamente come funziona un sistema. |
| **[Teach](https://github.com/mattpocock/skills)** | `Guide & Documentazione` | Genera mini-lezioni HTML interattive e schede pratiche riassuntive per spiegare un concetto o una piattaforma un passo alla volta. |
| **[Marketing Psychology](https://github.com/coreyhaines31/marketingskills)** | `Marketing & Conversioni` | Applica oltre 70 modelli psicologici reali e playbook di conversione per far fidare gli utenti e migliorare landing page, prezzi e SEO. |
| **[xtool](https://github.com/xtool-org/xtool)** | `Mobile & iOS` | Compila, firma e installa vere app iPhone (iOS in Swift) direttamente da Windows o Linux, senza avere un Mac. |
| **[Reverse API Engineer](https://github.com/kalil0321/reverse-api-engineer)** | `Integrazioni & API` | Osserva il traffico di un sito web nel browser e genera automaticamente il codice pulito per collegarti ai suoi dati. |
| **[Agent-Reach](https://github.com/Panniantong/agent-reach)** | `Dati Web & Ricerca` | Dà ai tuoi agenti AI accesso gratuito a X/Twitter, Reddit, YouTube, GitHub e forum senza pagare API. |

---

## Strumenti Operativi (14 selezionati)

| Strumento | Categoria | Cosa fa in una riga |
| :--- | :--- | :--- |
| **[Colibrì (JustVugg)](https://github.com/JustVugg/colibri)** | `Ottimizzazione & Agenti AI` | Motore di inferenza AI gerarchico in C puro (Apache 2.0) che fa girare modelli MoE enormi e generazione immagini (Qwen-Image-2.1) su PC consumer combinando VRAM CUDA, RAM e SSD NVMe. |
| **[DeskDive](https://github.com/lymvista/DeskDive)** | `Automazione Desktop` | Alternativa ultra-leggera in Rust puro (~12-16 MB, senza Electron/Chromium) a OpenAI Skydive e Freefall: controllo schermo, voce e server MCP stdio per Windows, Linux e macOS. |
| **[CyberStrike](https://github.com/CyberStrikeus/CyberStrike)** | `Sicurezza & Audit` | Framework open source di penetration testing guidato da agenti AI da terminale (TypeScript/npm + MCP) compatibile con Claude, GPT, Gemini e oltre 150 modelli. |
| **[NVIDIA PersonaPlex (7B Full-Duplex Voice)](https://github.com/NVIDIA/personaplex)** | `Video & Media` | Modello vocale AI full-duplex da 7B ufficiale NVIDIA (basato su Moshi): ascolta e parla contemporaneamente in locale su GPU RTX con controllo di voce e ruolo. |
| **[Freefall](https://github.com/walidboulanouar/freefall)** | `Automazione Desktop` | Alternativa open source (MIT) a OpenAI Skydive: agente vocale + controllo schermo multi-modello con dry-run di default e kill-switch Escx2. |
| **[Harness² (Google Cloud AI Research)](https://github.com/google-research/harness2)** | `Ottimizzazione & Agenti AI` | Framework open-source (Apache 2.0) di Google Cloud AI Research e Northwestern per auto-migliorare l'harness esterno di un agente (prompt, guardrail, memoria, skill e tool) senza toccare i pesi del modello. |
| **[TokenEconomizer (Microsoft & UC Berkeley)](https://github.com/microsoft/TokenEconomizer)** | `Ottimizzazione & Agenti AI` | Controller open-source (MIT) che taglia del 18-31% i costi token di Claude Code, Codex e Copilot CLI estraendo micro-skills dalle sessioni passate e potando tool/MCP inutilizzati. |
| **[OpenSanctions](https://github.com/opensanctions/opensanctions)** | `Dati Web & Ricerca` | Database aperto su sanzioni internazionali, persone esposte politicamente (PEP) e legami societari da fonti pubbliche ufficiali. |
| **[DeerFlow 2.0 (ByteDance)](https://github.com/bytedance/deer-flow)** | `Agenti AI & Automazione` | SuperAgent harness open-source di ByteDance che orchestra sub-agenti, memoria, sandbox e skill estensibili per ricerche e coding. |
| **[OpenBB](https://github.com/OpenBB-finance/OpenBB)** | `Dati Web & Ricerca` | Piattaforma open-source di dati finanziari, macroeconomici e aziendali in Python: tutte le fonti di mercato in un solo posto. |
| **[Codebase Memory MCP](https://github.com/DeusData/codebase-memory-mcp)** | `Qualità Codice & Regole` | Server MCP locale che mappa tutto il tuo repository in un grafo SQLite (tree-sitter), tagliando fino a 4x i token e le ricerche a vuoto. |
| **[RAG-Anything](https://github.com/HKUDS/RAG-Anything)** | `Agenti AI & Automazione` | Motore RAG multimodale open-source (basato su LightRAG) che legge PDF, DOCX, tabelle complesse, formule e grafici costruendo un Knowledge Graph + indice vettoriale. |
| **[Paperclip](https://github.com/paperclipai/paperclip)** | `Agenti AI & Automazione` | Pannello di comando visivo per coordinare squadre di agenti AI (CEO, CTO, Sviluppatori, Marketing) con tetto massimo di spesa e approvazioni umane. |
| **[Agent Desktop](https://github.com/vercel-labs/agent-desktop)** | `Automazione Desktop` | Permette a Claude Code e agli agenti AI di usare i programmi del tuo PC leggendo pulsanti e campi direttamente dal sistema, senza muovere il mouse. |

---

## Avvio rapido in locale (Zero dipendenze esterne)

Blooder usa esclusivamente la libreria standard di **Python 3.10+** (`http.server` + `sqlite3`) con interfaccia **Red Matrix** e font locali inclusi.

```bash
git clone https://github.com/streetkin/BLOODER.git
cd Blooder
python app.py
```

- **App Desktop Windows (1 clic, consigliato):** fai doppio click su **`installa_app_desktop.bat`** per creare l'icona **BLOODER** sul Desktop e nel Menu Start. Si apre come finestra app dedicata senza console (`launch_blooder.pyw` su `127.0.0.1:8766`) e spegne automaticamente il server locale quando la chiudi.
- **Avvio classico da browser:** su Windows puoi comunque usare **`avvia_blooder.bat`** (apre `http://127.0.0.1:8765`).
- Per verificare il database, aggiornare il catalogo JSON/README, controllare l'assenza di chiavi segrete e sincronizzare GitHub in un colpo solo, usa **`salva_progetto.bat`**.

---

## Sicurezza & Privacy by Design

- **Zero telemetria e zero cloud:** tutto gira su `127.0.0.1` e salva in `blooder.db` + `backup_libreria.json`.
- **Scudo anti-segreti integrato:** prima di ogni salvataggio Git, `sync_libreria.py` analizza i file tracciati e blocca automaticamente il commit se rileva chiavi private o token API.

---

## Licenza

Distribuito sotto licenza **[MIT](LICENSE)** — Copyright (c) 2026 **Raffaele Di Tullo**.
Le skill e gli strumenti di terze parti catalogati nella *Libreria Skill* e negli *Strumenti* appartengono ai rispettivi autori e mantengono le licenze dei relativi repository ufficiali.
