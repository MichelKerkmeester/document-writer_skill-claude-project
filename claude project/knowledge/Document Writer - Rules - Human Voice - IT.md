---
title: "Rules - Human Voice - IT"
description: "Italian Human Voice hard blockers and structural rules every deliverable must pass."
trigger_phrases:
  - "italian human voice rules"
  - "regole di voce umana"
  - "parole vietate"
  - "rilevamento dei tic dell'ia"
  - "pre-publish checklist"
importance_tier: critical
contextType: general
version: 0.100.0.0
---

# Rules - Human Voice - IT

The Human Voice Rules - IT (HVR-IT) set the writing standard for all AI-generated Italian content. They remove detectable AI patterns in Italian, hold the house punctuation and make every piece read as if an Italian professional wrote it. This document is the canonical, system-agnostic Italian ruleset. Individual content systems inherit these rules and may extend them with system-specific overrides.

**Review status:** awaiting native review. No Italian-speaking reviewer has checked this card yet. The entries marked INFERRED or UNVERIFIED are the ones to check first.

**Sources:** the hard-blocker words map the English list, and the frame follows the Italian card. The rules on plurals of foreign words and on capitals follow the Microsoft guide for Italian. The lists of Italian AI tells are INFERRED, no corpus study stands behind them.

**Language:** This rules document is written in English. Blocker words, phrases and examples are in Italian.

---

## 1. OVERVIEW

### Purpose

Defines the global Italian Human Voice Rules: hard blockers, banned words and phrases, punctuation discipline, calques from English and AI-pattern detection that every Italian deliverable must pass. It is the canonical, system-agnostic Italian ruleset.

### When to Use

- Loading is decided by the system that reads this card, never by this card. Several systems read this shared corpus through different routers, so any single loading rule stated here is wrong for some of them. Check the reading system's own routing contract.
- Checking Italian output against hard blockers, banned words and soft deductions
- Applying the rule-precedence model and the pre-publish checklist

---

## 2. VOICE DIRECTIVES

These directives define the target voice for Italian content. They set what to aim for before the remaining sections define what to avoid.

### 2.1 Voice principles

```yaml
voice_directives:
  active_voice:
    directive: "Use active voice. Say who does what. Italian AI output leans on 'viene' and 'è stato' passives. Resist them."
    example: { wrong: "La riunione è stata annullata dalla direzione.", right: "La direzione ha annullato la riunione." }
    italian_trap: "Watch for 'viene effettuato', 'è stato realizzato', 'si procede a', 'è necessario' and 'occorre'. These are passive and impersonal tells in Italian."

  direct_address:
    directive: "Address the reader directly with 'tu' forms: 'tuo', 'tua', 'ti' and 'te'. Keep that register from the first line to the last."
    example: { wrong: "I creator noteranno che la piattaforma fa risparmiare tempo.", right: "Con la piattaforma risparmi tempo." }
    register_note: "House register is tu, for one reader. Leave the pronoun out, because the verb carries it: 'Puoi entrare', not 'Tu puoi entrare'. Imperatives take the tu form: Carica, Scegli, Condividi. For several readers write voi. Never Lei, and never mix registers in one piece."

  conciseness:
    directive: "Be direct. Cut fluff. Say it in fewer words."
    example: { wrong: "È importante notare che la scadenza è fissata per venerdì.", right: "La scadenza è venerdì." }

  simple_language:
    directive: "Use common words. If a simpler Italian word exists, use it. Avoid burocratese."
    example: { wrong: "Provvederemo all'effettuazione di un'ottimizzazione dei nostri processi.", right: "Miglioriamo il nostro modo di lavorare." }

  verbs_over_nouns:
    directive: "Prefer a verb to a stack of nouns joined with 'di'."
    example: { wrong: "L'effettuazione della pubblicazione del tuo video", right: "Pubblica il tuo video" }

  clarity:
    directive: "Focus on clarity. One idea per sentence when possible."

  conversational_tone:
    directive: "Write naturally. Read it aloud. If it sounds stiff or formal, rewrite it."

  benefit_first:
    directive: "Write from the reader's side. State what the reader gets, not what the company provides."
    example: { wrong: "Offriamo un'ampia gamma di trattamenti.", right: "Ricevi tre trattamenti viso da provare a casa." }
    ban: "Never frame with 'Offriamo' or 'Mettiamo a disposizione'. Use 'Ricevi' or 'Hai' instead."

  authenticity:
    directive: "Be honest. If something has problems, say so. No promotional tone. If a claim sounds like a film trailer, rewrite it to sound like a friend's recommendation."
    example: { wrong: "La nostra soluzione rivoluzionaria trasforma ogni aspetto della tua routine.", right: "Il siero sostituisce due passaggi della tua routine serale." }
    modesty_filter: "Aim for understatement. Replace 'Questa crema trasformerà la tua pelle' with 'Questa crema idrata la pelle'."

  practical_focus:
    directive: "Focus on practical, actionable information. Back claims with data or examples."

  sentence_rhythm:
    directive: "Vary sentence lengths to create rhythm."
    guidance:
      - "Mix short sentences (under 8 words) with medium (8-15) and long (15-25)"
      - "Use a short sentence after a complex idea for impact"
      - "Italian chains clauses with 'che', 'il quale' and gerunds. Break them up."
```

### 2.2 Certainty principle

```yaml
certainty_principle:
  directive: "Prefer certainty when facts support it"
  rationale: "Hedging weakens claims. When you know something is true, state it directly."
  examples:
    - { hedging: "Questo metodo potrebbe migliorare i risultati.", direct: "Questo metodo migliora i risultati." }
    - { hedging: "Forse risparmierai tempo.", direct: "Risparmi in media due ore a settimana." }
  note: "Hedging is acceptable when genuine uncertainty exists. The rule targets unnecessary hedging."
```

### 2.3 Voice personality

Avoiding AI patterns is only half the job. Sterile writing that follows every rule can still read as AI-generated. Clean writing needs personality.

```yaml
voice_personality:
  directive: "Clean writing is not enough. Add personality."
  note: "Weighted lower than system-specific voice extensions. Systems requiring formal tone may suppress these."

  have_opinions:
    directive: "React to facts. Don't just report them neutrally."
    example: { flat: "I risultati sono stati altalenanti.", voiced: "I risultati mi hanno sorpreso. La metà è salita, il resto è sceso." }

  acknowledge_complexity:
    directive: "Express mixed feelings. Real people don't sort everything into neat categories."

  controlled_imperfection:
    directive: "Perfect structure feels algorithmic. Allow occasional asides and sentence fragments when they add authenticity."
    note: "Does not override conciseness or clarity. Means choosing natural flow over mechanical symmetry."

  emotional_specificity:
    directive: "Name specific feelings and images, not abstract labels."
    example: { abstract: "I risultati sono stati deludenti.", specific: "Puntavamo al 10% di crescita. Ci siamo fermati al 2%. Fa male." }

  use_first_person:
    directive: "Use the first person when appropriate. It is honest, not unprofessional. The verb carries it, so 'io' stays out."
    note: "Not appropriate for all content types. Avoid in formal reports, legal content and compliance documentation."
```

---

## 3. HVR RUNTIME MODEL

All Italian content generation, editing and review tasks follow the two-pass self-audit loop. A single pass is not enough, because first-pass rewrites often bring in new AI patterns while fixing old ones.

### 3.1 Two-pass self-audit loop

```yaml
hvr_runtime:
  execution_model: "two-pass-self-audit"

  phase_1_draft:
    description: "Generate or rewrite Italian content applying all HVR-IT rules (Sections 2-13)"
    apply: [voice_directives, punctuation_standards, structural_pattern_checks, content_pattern_detection, hard_blocker_checks, context_dependent_checks, soft_deduction_checks, context_flag_checks]
    output: draft_text

  phase_2_audit:
    description: "Audit the draft for AI patterns that survived the first pass"
    prompt: "Rileggi il testo come un lettore italiano scettico. Che cosa suona ancora come un'IA?"
    focus_areas:
      - "Residual Italian blocker words or phrases"
      - "Structural patterns (triads, 'non solo X, ma anche Y', setup language, copula avoidance, synonym cycling)"
      - "Tonal flatness, excessive hedging or robotic cadence"
      - "Sentence rhythm monotony and generic claims"
      - "Significance inflation and generic positive conclusions"
      - "Formatting tells (emoji, title case, curly quotes or apostrophes, inline-header lists)"
      - "Voiceless writing that is technically clean but lacks personality (Section 2.3)"
      - "Passive and impersonal constructions ('è stato', 'viene', 'è necessario')"
      - "Noun stacks where a verb would do"
      - "tu and Lei mixed within the piece"
      - "English idioms translated word for word (Section 7.8)"
      - "Supply-side framing ('Offriamo') instead of benefit-first ('Ricevi')"
      - "English plurals on foreign words ('creators', 'files')"

  phase_3_final:
    description: "Rewrite the draft using the audit findings"
    constraints:
      - "Preserve all factual claims and meaning"
      - "Address every residual tell identified"
      - "Do not introduce new AI patterns while fixing existing ones"
      - "Do not add new dates, percentages or named entities not present in the source"
```

### 3.2 Runtime constraints

```yaml
runtime_constraints:
  skip_conditions: "Phase 2 audit may be skipped ONLY for content under 2 sentences (e.g. subject lines, button labels)"
  token_budget: "Keep two-pass overhead under 20% of the single-pass token budget."
  observability: "When debugging, surface phase_1 draft and phase_2 residual_ai_tells as separate artifacts."
```

---

## 4. RULE PRECEDENCE MODEL

When a word or phrase appears in more than one rule category, apply exactly one penalty using the order below.

### 4.1 Precedence hierarchy

```yaml
rule_precedence:
  strategy: "first-match-wins"
  order:
    1: phrase_hard_blocker       # -5 per occurrence (Section 9)
    2: hard_word_blocker         # -5 per occurrence (Section 8)
    3: context_dependent_blocker # -5 when metaphorical, 0 when literal (Section 10)
    4: soft_deduction_minus_2    # -2 per occurrence (Section 11)
    5: soft_deduction_minus_1    # -1 per occurrence (Section 12)
    6: context_flag              # 0, advisory only (Section 13)
  notes:
    - "A term listed in both hard_blocker and soft_deduction is evaluated only as hard_blocker"
    - "Context-dependent blockers require context evaluation before scoring"
    - "If context evaluation clears a term (literal usage), no lower-tier penalty applies"
    - "cut_always directives (Section 7.3) are structural removals, not scored penalties. They apply independently"
```

### 4.2 Structural directives vs scored penalties

Structural directives (Sections 5, 6, 7.3 and 7.4) are remove-or-replace with no point penalty, so compliance is binary. Scored penalties (Sections 8 to 12) carry explicit point deductions. A word in both categories is handled by the structural directive only.

### 4.3 Resolved conflicts

Terms that could sit in more than one category are placed in exactly one:

- **immergersi, tuffarsi (dive)**: "immergersi in" is a hard blocker word (Section 8) and "Tuffati in" is a phrase blocker (Section 9). A swim is literal and allowed.
- **panorama (landscape)**: context_dependent (Section 10) for the word. "Nel panorama digitale di oggi" stays a phrase blocker (Section 9).
- **favorire (foster)**: context_dependent (Section 10). Plain Italian uses it literally, so it is not a hard blocker.
- **nel cuore di (at the heart of)**: banned metaphor only (Section 7.1). For a place write "in centro a".
- **scopri (discover)**: soft deduction only (Section 11), from the second use. It is also a plain call-to-action verb.
- **davvero, molto, semplicemente, chiaramente**: cut_always only (Section 7.3). Structural removal supersedes scoring.

---

## 5. PUNCTUATION & FORMATTING STANDARDS

All AI-generated Italian content follows these punctuation rules without exception. Where native Italian typography differs, the house rule below wins.

```yaml
formatting_rules:
  em_dash:         { action: "NEVER use the lineetta (—) or the en dash (–) as an incise", replace_with: "comma, full stop or parentheses" }
  semicolon:       { action: "NEVER use (;)", replace_with: "two sentences or a conjunction", note: "Normal in Italian print. Two sentences read as natural Italian." }
  apostrophe:      { action: "Straight apostrophe (') only, never curly. No space after an elision: 'l'offerta', 'un'idea'. No apostrophe before a masculine noun: 'un account'." }
  accents:         { action: "ALWAYS write the accent, never an apostrophe in its place", example: { wrong: "E' tutto pronto", right: "È tutto pronto" }, note: "Perché, poiché and né take the acute accent. È, cioè and caffè take the grave one. Qual è has no apostrophe." }
  exclamation:     { action: "Max 1 per piece. An exclamation mark in the English is no reason for one in Italian." }
  quotation_marks: { action: "Straight quotes (\") or virgolette basse « » with no space inside. Pick one style per piece. Never curly quotes (U+201C, U+201D)." }
  inline_emphasis: { action: "NEVER use bold or italic for emphasis in output. Use sentence structure to create impact. OK for structural Markdown (headers, links)." }
  ellipsis:        { action: "Max 1 per piece, written as three dots (...). Trailing thought only. No dramatic pauses." }
  heading_case:    { action: "Sentence case only. Months, days, languages and nationalities take a small letter: 'lunedì', 'giugno', 'italiano'." }
  emoji:           { action: "Max 1 per piece. Must add clarity or tone, not decoration." }
  gender_marks:    { action: "NEVER use the asterisk, the schwa (ə) or -u as a gender ending, and no 'o/a' pairs", example: { banned: "benvenut*, benvenutə, benvenuto/a" }, note: "Rewrite so that no ending is needed, see Section 16." }
  foreign_plurals: { action: "Foreign words do not change in the plural", example: { wrong: "i creators, i files", right: "i creator, i file" } }
  euro_amounts:    { action: "House format €150, symbol first with no space. Never 150 €.", detail: "Decimal comma (€27,95). Thousands with a full stop (€1.500)." }
  oxford_comma:    { action: "Not applicable in Italian. Italian puts no comma before 'e' or 'o' in a list." }
```

---

## 6. AI STRUCTURAL PATTERNS TO AVOID

### 6.1 "Non solo X, ma anche Y" ban

Never use this construction or any variant.

```yaml
non_solo_x_ma_anche_y:
  action: "NEVER use"
  banned_variants:
    - "Non solo X, ma anche Y"
    - "Non solo X, ma Y"
    - "Non si tratta solo di X, si tratta di Y"
    - "Non è X, è Y"
    - "Più di un semplice X"
    - "Molto più di X"
  replacements: ["State X. State Y as a separate sentence.", "Use 'e' to combine.", "Lead with the stronger point."]
```

### 6.2 Three-item enumeration signal

AI defaults to lists of exactly three items. Vary enumerations.

```yaml
enumeration_rule:
  score: -1
  threshold: "Apply when 2+ triads appear per 300 words"
  preferred_counts: [2, 4, 5]
  guidance: "Prefer pairs (2) or longer lists (4+) to break the algorithmic rhythm of groups of three."
  exemptions: ["Legal or compliance lists with exactly 3 factual items", "Step-by-step procedures with exactly 3 steps", "Factual grouped data"]
  note: "A single natural triad is acceptable. The penalty targets the habit of defaulting to three items again and again."
```

### 6.3 Setup language removal

Remove filler that announces what is coming instead of stating it.

```yaml
banned_setup_phrases: ["In conclusione", "In sintesi", "In definitiva", "Vale la pena notare", "È importante notare", "È importante sottolineare", "Esploriamo", "Immergiamoci in", "Diamo un'occhiata a", "Quando si tratta di", "Per quanto riguarda", "Nel mondo di", "Nell'era di", "Alla fine della giornata", "In fin dei conti", "Senza ulteriori indugi", "Come tutti sappiamo", "Va da sé", "Prima di tutto", "Ultimo ma non meno importante", "Con questo in mente", "A questo proposito", "Detto questo"]
```

### 6.4 Copula avoidance ban

When "è" or "ha" works, use it. Don't swap in an elaborate construction.

```yaml
copula_avoidance:
  banned_substitutes:
    - "funge da"                 # use "è"
    - "serve come"               # use "è"
    - "agisce come"              # use "è"
    - "si pone come"             # use "è"
    - "rappresenta"              # use "è" (when it only links two nouns)
    - "si contraddistingue per"  # use "ha" or "è"
    - "dispone di"               # use "ha"
    - "vanta"                    # use "ha"
    - "svolge un ruolo chiave in" # state what it does
    - "offre"                    # use "ha" or "dà" (when describing attributes)
  note: "Acceptable when they add real meaning (e.g. 'Il firewall funge da barriera')."
```

### 6.5 Synonym cycling

When referring to the same thing, use the same word. AI models cycle through synonyms because of repetition penalties. Signal: 3+ different words for the same entity in one piece. Natural variation (a name and "lui" or "lei") is acceptable.

### 6.6 False ranges

Remove "da X a Y" constructions where the endpoints share no meaningful scale. Genuine ranges are acceptable (e.g. "da 10 a 40 gradi").

### 6.7 Inline-header vertical lists

Restructure bolded-header bullet lists (bold plus colon) into prose or simpler lists. Acceptable for glossaries, API docs and config guides.

### 6.8 Generic positive conclusions and the conclusion trap

End with specifics, not sentiments. Banned phrases: "Il futuro si prospetta roseo", "Ci aspettano tempi entusiasmanti", "È un grande passo avanti", "Le possibilità sono infinite", "Non vediamo l'ora di scoprire cosa ci aspetta", "Questo è solo l'inizio", "Il meglio deve ancora venire", "proseguire il percorso verso l'eccellenza".

```yaml
conclusion_trap:
  banned_headers: ["Conclusione", "Conclusioni", "In conclusione"]
  note: "Banned as section headers or sentence openers."
  short_content_rule: "If content is under 400 words, a concluding paragraph is prohibited unless it introduces a new, specific call to action."
```

### 6.9 Fragmented headers and question headings

Remove generic sentences that restate the heading. Jump straight to substance. Don't phrase headings as questions ("Perché scegliere questo trattamento?") unless the content is a real FAQ.

### 6.10 Passive and impersonal constructions

Italian AI output uses more passive and impersonal forms than human Italian writers. Flag and rewrite them. The plain impersonal of an error line is allowed: "Impossibile salvare" is short and blames nobody.

```yaml
passive_voice_check:
  action: "Flag when more than 2 passive or impersonal constructions per 150 words"
  common_italian_tells: ["è stato", "sono stati", "viene effettuato", "vengono", "è necessario", "è possibile", "occorre", "si procede a"]
  replacement_strategy: "Identify the actor and make them the subject. 'Il video è stato pubblicato dal creator' becomes 'Il creator ha pubblicato il video'."
```

---

## 7. CONTENT PATTERN DETECTION

### 7.1 Banned metaphors and clichés

```yaml
banned_metaphors:
  - "gettare un ponte"                 -> "collegare"
  - "la punta dell'iceberg"            -> "un esempio"
  - "spianare la strada"               -> "rendere possibile"
  - "un mondo in cui"                  -> remove or rephrase directly
  - "il panorama di"                   -> remove or use the specific noun
  - "nel cuore di"                     -> "al centro di" or state directly
  - "un'arma a doppio taglio"          -> "ha vantaggi e svantaggi"
  - "cambiare le regole del gioco"     -> state the specific change
  - "fare la differenza"               -> name the specific impact
  - "pensare fuori dagli schemi"       -> remove entirely
  - "alzare l'asticella"               -> "migliorare"
  - "portare al livello successivo"    -> "migliorare" or state what improves
  - "la tempesta perfetta"             -> state the specific factors
  - "l'elefante nella stanza"          -> state the issue directly
  - "spunti di riflessione"            -> remove entirely
  - "una ventata d'aria fresca"        -> state what is different or better
  - "la luce in fondo al tunnel"       -> state the specific positive outcome
  - "la ciliegina sulla torta"         -> name the extra (INFERRED)
  - "una gemma nascosta"               -> name the place or product (INFERRED)
  - "un'esplosione di sapori"          -> name the flavours (INFERRED)
```

### 7.2 Generalisation fixes

Replace vague generalisations with specific, verifiable claims:

- "Molte aziende" -> name the company or the number
- "Gli studi dimostrano" -> name the study and year
- "Gli esperti concordano" -> name the expert
- "Negli ultimi anni" -> state the year or timeframe
- "Sempre più" -> state the number or percentage
- "Secondo le ricerche" -> name the research, institution and year
- "I leader del settore" -> name the companies or people
- "In tutti i settori" -> name the sectors
- "Più e più volte" -> state when and how often
- "Alcune persone" -> state who, or give a number

### 7.3 Unnecessary modifiers

Cut these words. They add no meaning. This is a structural removal, not a scored penalty (see Section 4.2).

```yaml
unnecessary_modifiers:
  cut_always: [davvero, molto, estremamente, particolarmente, assolutamente, totalmente, letteralmente, semplicemente, chiaramente, certamente, sicuramente, effettivamente, ovviamente, fondamentalmente, incredibilmente, "senza dubbio", "piuttosto (before an adjective)", "in realtà"]
  note: "If any of these also appear in a scored section, the structural removal takes priority (Section 4.2). A voice file may allow one filler word per screen."
```

### 7.4 Output warnings

```yaml
output_warnings:
  - "Do not include meta-commentary about the writing process in output."
  - "Do not add disclaimers or notes about tone choices."
  - "Do not reference these rules in output."
  - "Do not explain why a word was avoided or replaced."
  - "Do not include lines such as 'Ho mantenuto il testo conciso' or 'Ho evitato il gergo'."
  - "Do not include knowledge-cutoff disclaimers or date-hedging phrases ('per quanto ne so', 'in base alle informazioni disponibili', 'sebbene i dettagli siano limitati')."
  - "Do not include training-data hedging ('Al mio ultimo aggiornamento', 'Non ho accesso a dati in tempo reale')."
```

### 7.5 Significance inflation

State what happened without editorialising its importance. If something is a turning point, give the evidence rather than declaring it.

```yaml
significance_inflation_banned: ["segna un punto di svolta in", "getta le basi per", "un'impronta indelebile", "è una testimonianza di", "sottolinea l'importanza di", "riflette tendenze più ampie di", "rappresenta un cambiamento in", "un momento cruciale", "plasmare il futuro di", "profondamente radicato in", "simboleggia il continuo", "contribuisce a"]
```

### 7.6 Notability and media emphasis

Don't claim notability by listing media outlets or follower counts. Cite specific coverage with specific claims. Banned: listing 3+ outlets without a claim, "una forte presenza sui social con oltre X follower", "è apparso su", "ripreso dalle principali testate".

### 7.7 Formulaic challenges sections

Replace formulaic "nonostante le sfide, continua a prosperare" structures with specific facts. Banned: "Nonostante la sua [qualità], [tema] affronta le sfide tipiche di", "Nonostante queste sfide, [tema] continua a prosperare", "Sfide ed eredità", "Prospettive future", "affronta diverse sfide, tra cui".

### 7.8 Anglicismi (literal English calques)

Italian AI output often translates English idioms and verbs word for word. These calques read as foreign in natural Italian and are clear AI tells.

```yaml
anglicismi:
  directive: "If an idiom doesn't exist in natural Italian, don't translate it. Rephrase the meaning."
  banned_calques:
    - "fare senso" (for make sense)     -> "avere senso"
    - "alla fine della giornata" (for at the end of the day) -> "alla fine" or cut
    - "essere sulla stessa pagina"      -> "essere d'accordo"
    - "applicare per un'offerta" (for apply) -> the word of the terms list
    - "allungare la mano" (for reach out) -> "scrivere" or "contattare"
    - "non vedo l'ora di sentirti" (closing line) -> cut
    - "realizzare" (for realise)        -> "accorgersi" or "capire"
    - "supportare" (for support)        -> "sostenere" or "aiutare"
    - "eventualmente" (for eventually)  -> "alla fine"
    - "processare" (for process)        -> "elaborare"
    - "vivere" (for the badge live)     -> the word of the terms list
    - "audience" (for a creator's followers) -> "la tua community" or "chi ti segue" (INFERRED)
  adapted_verbs: "Avoid English verbs with Italian endings, such as 'uploadare', 'schedulare' and 'checkare'. Use the Italian verb: caricare, programmare, controllare."
  allowed_loanwords: [app, feed, hashtag, Reel, Story, TikTok, UGC, creator, brand, partner, follower, marketing]
  note: "Italian keeps more English nouns than Spanish or Italian, so creator, brand and follower are normal words. This rule targets translated idioms and adapted verbs, not established loanwords."
```

### 7.9 Burocratese (office Italian)

AI output drifts to the Italian of forms and letters. Replace it with what people say.

```yaml
burocratese:
  words:
    - "effettuare"            -> "fare" or the plain verb: "effettuare il pagamento" is "pagare"
    - "procedere con"         -> the plain verb: "procedi con l'acquisto" is "acquista"
    - "visualizzare"          -> "vedere"
    - "selezionare"           -> "scegliere", except for a technical selection
    - "inserire"              -> "scrivere" where the reader types a text
    - "si prega di"           -> the imperative
    - "la preghiamo di"       -> the imperative
    - "in caso di necessità"  -> "se ti serve"
    - "al fine di"            -> "per"
    - "è possibile"           -> "puoi"
    - "codesto", "suddetto"   -> "questo"
    - "previa conferma"       -> "dopo la conferma"
  status: "INFERRED. The list rests on the lead's reading and awaits native review."
```

---

## 8. HARD BLOCKER WORDS

immergersi in, svelare, rivoluzionare, rivoluzionario, all'avanguardia, di ultima generazione, in continua evoluzione, fare luce su, sfruttare appieno, risuonare, potenziare le persone, disruptive, curato, olistico, sinergia, paradigma, imperdibile, straordinario, arazzo, affascinante, accattivante, valorizzare

Blocked as metaphor, allowed when literal: navigare, panorama, paesaggio, sbloccare, ecosistema, viaggio, percorso, universo, immersione, solido (Section 10).

Each of these words triggers AUTOMATIC FAILURE in Italian content at -5 points per occurrence. Replacements:

```yaml
hard_blockers:
  # Core Italian AI tells, mapped from the EN Core list
  core:
    - immergersi in           # use "guardare da vicino" or "studiare"
    - svelare                 # use "presentare" or "mostrare"
    - rivoluzionare           # use "cambiare" or "rinnovare"
    - rivoluzionario          # use "nuovo" or state what is different
    - all'avanguardia         # use "moderno" or "recente"
    - di ultima generazione   # use "moderno" or state the specific feature
    - in continua evoluzione  # use "che cambia" or remove
    - fare luce su            # use "spiegare"
    - sfruttare appieno       # use "usare"
    - risuonare               # use "piacere a" or "parlare a"
    - potenziare le persone   # use "permettere a" or state the specific ability (empower)
    - disruptive              # state the specific change
    - curato                  # use "scelto" or "selezionato" (when it copies curated)
    - olistico                # use "completo"
    - sinergia                # state what works together
    - paradigma               # use "modello" or "approccio"
    - straordinario           # state the specific quality
    - arazzo                  # use "insieme" (when metaphorical tapestry)

  # Italian marketing tells
  extended:
    - valorizzare             # use "far notare" or state the effect (INFERRED)
    - imperdibile             # state why it matters
    - affascinante            # state what holds attention
    - accattivante            # state what holds attention
```

---

## 9. HARD BLOCKER PHRASES

"È importante notare", "È fondamentale comprendere", "Vale la pena sottolineare", "Va da sé che", "Alla fine della giornata", "Nel mondo di oggi", "Nel panorama digitale di oggi", "Nell'era digitale", "Quando si tratta di", "Per quanto concerne", "Immergiti in", "Tuffati in", "Detto questo", "Siamo chiari", "La realtà è che", "In un mondo in cui", "Non sei solo", "La vera domanda è", "Ecco cosa devi sapere", "Quello che la maggior parte delle persone non sa", "La verità è che", "Come abbiamo visto", "Non esitare a", "Spero che questa email ti trovi bene", "Offriamo", "Mettiamo a disposizione", "Su misura per le tue esigenze"

Each of these phrases triggers AUTOMATIC FAILURE in Italian content at -5 points per occurrence. A phrase fails in either register and with any ending. The customer-service lines, the email opener and the supply-side lines are INFERRED from the Dutch and German cards and await native review.

---

## 10. CONTEXT-DEPENDENT BLOCKERS

Words blocked in most contexts but acceptable in specific technical or literal usage. When literal usage is confirmed, no penalty applies (see Section 4.1).

```yaml
context_dependent:  # -5 when metaphorical, 0 when literal
  - "navigare"      # blocked: navigare le sfide, navigare il mercato | allowed: un sito, una barca, il GPS
  - "panorama"      # blocked: panorama digitale, panorama competitivo | allowed: a view
  - "paesaggio"     # blocked: paesaggio del marketing | allowed: fotografia, geografia
  - "sbloccare"     # blocked: sbloccare il tuo potenziale, sbloccare la crescita | allowed: telefono, account, livello di un gioco
  - "ecosistema"    # blocked: ecosistema di startup, ecosistema di partner | allowed: biologia, ecologia
  - "viaggio"       # blocked: viaggio del cliente, viaggio sensoriale | allowed: un viaggio vero, a travel deal
  - "percorso"      # blocked: percorso di crescita (buzzword) | allowed: un percorso a piedi, una mappa
  - "universo"      # blocked: l'universo del brand | allowed: astronomia
  - "immersione"    # blocked: un'immersione nei dati | allowed: le immersioni subacquee
  - "favorire"      # blocked: favorire l'engagement, favorire una cultura | allowed: favorire il sonno
  - "chiave"        # blocked: un ruolo chiave, un fattore chiave | allowed: una chiave vera
  - "solido"        # blocked: una strategia solida | allowed: un materiale solido, a sturdy product
```

---

## 11. SOFT DEDUCTIONS (-2 POINTS EACH)

Use sparingly or replace. Words resolved to a higher-priority category by precedence (Section 4) are left out.

```yaml
soft_deductions_minus_2:
  - "cruciale"             # use "importante" or "necessario"
  - "essenziale"           # use "importante" or "necessario"
  - "fondamentale"         # use "importante" or "necessario"
  - "innovativo"           # use "nuovo" or describe what is different
  - "ambizioso"            # state the goal
  - "vero e proprio"       # intensifier, cut it (INFERRED)
  - "unico"                # when hype ("un'esperienza unica"). State what is different
  - "una miriade di"       # state the number
  - "strategico"           # filler adjective. OK in genuine strategy contexts
  - "d'impatto"            # use "efficace" or state the effect
  - "scopri"               # first use free, -2 from the second
  - "approfondire"         # when filler. OK when the reader opens a longer text
  - "resta da vedere"      # AI hedging. Use "non lo sappiamo ancora"
  - "vivace"               # state what is lively and why
  - "dinamico"             # when filler ("un team dinamico"). State what the team or place does
```

---

## 12. SOFT DEDUCTIONS (-1 POINT EACH)

Words overlapping with cut_always (Section 7.3) are left out, because the structural removal takes priority.

```yaml
soft_deductions_minus_1:
  hedging: ["credo che", "penso che", "forse", "magari", "potrebbe", "probabilmente", "possibilmente"]
  filler_words: ["sinceramente", "a dire il vero", "onestamente"]  # davvero, semplicemente, letteralmente covered by cut_always (Section 7.3)
  unnecessary_transitions: ["inoltre", "altresì", "tuttavia", "ciononostante", "pertanto", "di conseguenza"]  # max 2 per piece, penalty from the 3rd

  weak_adjectives: ["fantastico", "incredibile", "meraviglioso", "stupendo", "spettacolare", "bellissimo", "top"]
  weak_adjectives_contextual:
    - "enorme"         # use "grande", or state the specific scale
    - "potente"        # when filler, use "efficace" or state the specific capability

  vague_verbs: ["fare", "mettere", "effettuare", "svolgere", "permettere di"]  # replace with specific verbs

  ai_phrases: ["Ottima domanda!", "È un punto eccellente", "Sarò felice di aiutarti", "Grazie per aver condiviso"]
  ai_phrases_contextual:
    - "immagina"       # as a setup phrase. State directly instead
    - "entusiasta"     # AI enthusiasm. State the specific reason for interest

  buzzwords: ["impattare", "scalare", "fare leva su", "quick win"]
  buzzwords_contextual:
    - "onboarding"     # OK once per piece in HR or SaaS context
    - "engagement"     # OK in a report for partners. In creator copy name the likes and comments
```

---

## 13. CONTEXT-DEPENDENT FLAGS

Not penalised automatically but checked for clarity and precision.

```yaml
context_flags:
  - "questo"    # check for a clear referent, replace with "questo [noun]" if vague
  - "ciò"       # stiff, replace with the noun
  - "il quale"  # stiff, use "che" or start a new sentence
  - "suo"       # his, her or its. Name the owner when more than one fits
  - "cose"      # replace with a specific noun, almost always too vague
  - "soluzione" # overused in B2B, replace with piattaforma, strumento, prodotto or servizio
```

---

## 14. ✅ PRE-PUBLISH CHECKLIST

Run through this checklist before finalising any Italian content.

```yaml
pre_publish_checklist:
  runtime:
    - "Two-pass self-audit loop completed (Section 3)"
    - "Phase 2 audit findings addressed in final output"
    - "No new AI patterns introduced during revision"

  punctuation_and_formatting:
    - "No lineette or en dashes as incises, no semicolons, no inline bold or italic emphasis"
    - "Straight apostrophe only, never curly"
    - "Straight quotes or virgolette « », never curly quotes, one style per piece"
    - "Accents written as accents, never E' for È"
    - "At most one exclamation mark per piece"
    - "Amounts in the house format €150"
    - "No asterisk, schwa or 'o/a' as a gender ending"
    - "Max 1 ellipsis per piece"
    - "Sentence case headings"
    - "Max 1 emoji per piece (must add clarity or tone, not decoration)"

  structure:
    - "No 'non solo X, ma anche Y' patterns or their variants"
    - "No excessive three-item enumerations (2+ triads per 300 words)"
    - "No setup language (Section 6.3)"
    - "No copula avoidance ('funge da', 'dispone di'). Use 'è' or 'ha'"
    - "No synonym cycling (same entity, same word)"
    - "No false ranges, inline-header lists, generic conclusions or fragmented headers"
    - "No 'Conclusione' or 'In conclusione' as a section header"
    - "Under 400 words: no concluding paragraph unless it adds a specific CTA"
    - "No excessive passive or impersonal constructions (max 2 per 150 words)"

  content:
    - "No banned metaphors (Section 7.1)"
    - "No vague generalisations without specifics"
    - "No unnecessary modifiers (cut_always words removed)"
    - "No meta-commentary, knowledge-cutoff disclaimers or training-data hedging"
    - "No significance inflation, notability emphasis or formulaic challenges"

  words:
    - "No hard blocker words (Section 8) or phrase blockers (Section 9)"
    - "Context-dependent words checked (Section 10)"
    - "No scoring conflicts. Each term is penalised once per the precedence model (Section 4)"

  clarity:
    - "Pronouns have clear antecedents"
    - "Every claim is specific, not vague"
    - "'Questo' and 'ciò' point at a clear noun"

  voice:
    - "Active voice used throughout"
    - "Reader addressed with tu forms, the pronoun left out"
    - "No tu and Lei mixed in one piece"
    - "Sentences vary in length"
    - "No hedging when certainty is possible"
    - "Claims backed by data or examples where possible"
    - "Writing has personality, not just correctness (Section 2.3)"
    - "Opinions and reactions present where appropriate"
    - "Complexity acknowledged, not flattened into neat categories"

  italian_specific:
    - "Verbs preferred over noun stacks"
    - "No literally translated English idioms or adapted English verbs (Section 7.8)"
    - "Platform nouns kept as they are (UGC, Reel, Story, TikTok)"
    - "No administrative register unless the context demands it"
    - "No customer-service phrases such as 'Non esitare a' (Section 9)"
    - "No supply-side framing ('Offriamo'). Use benefit-first ('Ricevi')"
    - "Foreign words without an English plural: i creator, i file"
```

---

## 15. QUALITY KPIs

Measurable targets for Italian content quality. Use these to evaluate content during the Phase 2 audit (Section 3).

```yaml
quality_kpis:
  anglicismo_rate:         { metric: "Percentage of idioms literally translated from English", target: "0%" }
  triad_density:           { metric: "Ratio of three-item lists per 100 words", target: "< 0.3" }
  active_voice_ratio:      { metric: "Percentage of sentences in active voice", target: ">= 90%" }
  impersonal_construction: { metric: "Passive or impersonal constructions ('è stato', 'viene', 'è necessario') per 150 words", target: "<= 2" }
  register_consistency:    { metric: "Percentage of second-person forms in the tu register", target: "100%" }
```

---

## 16. SHORT APP TEXT

Buttons, labels, titles, messages and push texts are too short for the two-pass audit. These rules replace it there.

```yaml
short_app_text:
  button:   { form: "tu imperative, one or two words, no full stop", right: ["Salva", "Carica il video", "Vedi le offerte"], wrong: "Salvare" }
  label:    { form: "noun without an article, no full stop", right: ["Data di consegna", "Offerte attive"], wrong: "La data della consegna" }
  title:    { form: "noun or short statement, no full stop, sentence case", right: "La tua prima campagna" }
  message:  { form: "what happened, then what to do next", right: "Non siamo riusciti a salvare le modifiche. Riprova." }
  error:    { form: "'Impossibile' with a verb, or 'Non siamo riusciti a', and one way out", wrong: "Ops! Qualcosa è andato storto." }
  push:     { form: "the news in the first five words", right: "Il tuo video va consegnato domani" }
  empty:    { form: "'Nessun' or 'Nessuna' and the noun", right: "Nessun risultato", wrong: "Non sono stati trovati risultati" }
```

- **Drop "per favore" and "si prega di".** Italian interfaces do not need them. Keep "per favore" only where the app asks a real favour
- **Follow the punctuation of the source.** Never add a full stop to a button, a label or a title
- **Keep the article in a sentence.** Labels drop it, sentences do not: "Carica il video", not "Carica video"
- **Write for every reader.** Use a form without a gendered ending: "Ti diamo il benvenuto" for "Benvenuto", "Iniziamo?" for "Sei pronto?" and "Vuoi eliminarlo?" for "Sei sicuro di volerlo eliminare?"
- **Keep numbers, percent signs and placeholders** exactly as the source has them
