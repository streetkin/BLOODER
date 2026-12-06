---
name: editorial-motion-2d
description: "Regia video explainer 2D vettoriale stile Vox/Linear: camera ferma zero tremolio, sfondi dark/crema a griglia, metafore SVG animate, micro-SFX e voce eleven_v4."
---
# Editorial Motion 2D — Regia Video Explainer Stile Vox / Linear

Usa questa Blooderskill ogni volta che devi produrre un **video explainer 9:16 o 16:9** che spieghi un concetto tecnico, strategico o di prodotto (AI, cybersecurity, SaaS, processi aziendali) con **chiarezza assoluta, zero tremolio e qualità da agenzia**.

---

## 1. Quando usare questa skill (e quando NO)
- **USA `editorial-motion-2d`** per explainer, concetti tecnici, confronti prima/dopo, pitch di prodotto e divulgazione AI/business.
- **USA Veo / video AI vero** quando servono scene fotorealistiche con volti umani o ambienti cinematografici reali.
- **USA screen-recording live 16:9 (Playwright + cursore animato)** per tutorial pratici su siti o software reali.
- **VIETATO:** mai simulare 3D fotorealistico con cilindri/coni WebGL o fare slideshow statici con `zoompan` su immagini ferme.

---

## 2. Le 5 Regole Ferree di Regia (Zero Tremolio)
1. **Camera ferma, oggetti vivi:** niente zoom continui che fanno girare la testa. Lo sfondo resta stabile e pulito; a muoversi con easing fisici (`cubic-out` / `spring`) sono solo gli elementi vettoriali dentro la scena.
2. **Due soli mondi cromatici a griglia millimetrica:**
   - **Atto 1 (Hook / Contrasto):** Dark profondo `#080D0A` (o `#0A0B0F`) con griglia sottilissima e accento vivo (es. emerald `#10B981` o crimson `#E11D48`).
   - **Atto 2 (Spiegazione / Prove):** Carta crema calda `#F7F7F2` con griglia millimetrica leggera, testo nero netto `#111111`, card bianche con ombre morbide reali.
3. **Testo guidato in alto, mai sopra la metafora:** le frasi principali scorrono nella fascia alta (`top: 6–14%`) con **evidenziazione colorata** solo sulle 1–2 parole chiave; il centro dello schermo è riservato al 100% alla metafora visiva.
4. **Libreria di Metafore Vettoriali 2D (HTML/SVG `frame(t)`):**
   - **Server Rack / Console Live:** LED che lampeggiano + righe di log con spunta verde `✓` che appaiono a tempo di voce.
   - **Cartellino / Sticker Animato:** badge o etichetta scritta in diretta da un tratto animato (`stroke-dashoffset`).
   - **Finestra Terminale / Build macOS:** righe di comando + barra di progresso reale che avanza al millisecondo.
   - **Card Citazione + Timbro:** fonte pulita su card bianca + timbro rosso/verde che impatta con leggera rotazione.
   - **Flip-Clock + Tabella Progressiva:** contatore meccanico numerico + righe di tabella che entrano una alla volta sincronizzate alla frase.
5. **Audio-First + Micro-SFX chirurgici:**
   - Genera prima la voce italiana pulita (`eleven_v4`, EQ broadcast `-15 LUFS`, pause naturali KERYX) e misura i timestamp reali di ogni frase.
   - Usa **micro-SFX secchi** (`tick`, `pop`, `penna`, `timbro`, `chime`) sincronizzati sull'entrata di ogni elemento invece di basi musicali invadenti che coprono il parlato.

---

## 3. Motore Tecnico Consigliato
- **Rendering deterministico `frame(t)`:** pagina HTML/SVG/CSS (o **`OpenFilm`** `github.com/openfilm/openfilm` per timeline editor live nel browser) catturata frame-by-frame a `30fps` o `60fps` con Playwright + FFmpeg (`libx264 -crf 18 -pix_fmt yuv420p`, AAC `192k`, `-movflags +faststart`).
- **QA Visivo Obbligatorio:** estrai sempre almeno 5 fotogrammi chiave + campione audio mixato e ispezionali prima di consegnare. Zero testi tagliati, zero sovrapposizioni tra titolo in alto e metafora al centro.
