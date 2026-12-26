---
title: "Rules - Human Voice - ES"
description: "Spanish Human Voice hard blockers and structural rules every deliverable must pass."
trigger_phrases:
  - "spanish human voice rules"
  - "reglas de voz humana"
  - "palabras prohibidas"
  - "detección de patrones de ia"
  - "pre-publish checklist"
importance_tier: critical
contextType: general
version: 0.100.0.0
---

# Rules - Human Voice - ES

The Human Voice Rules - ES (HVR-ES) set the writing standard for all AI-generated Spanish content. They remove detectable AI patterns in Spanish, hold the house punctuation and make every piece read as if a professional from Spain wrote it. This document is the canonical, system-agnostic ruleset for the Spanish of Spain. Individual content systems inherit these rules and may extend them with system-specific overrides.

**Review status:** awaiting native review. No Spanish-speaking reviewer has checked this card yet. The entries marked INFERRED or UNVERIFIED are the ones to check first.

**Sources:** the hard-blocker words map the English list, and the frame follows the Spanish card. The Spain forms in Section 7.9 come from language research, where the Microsoft guide for Spain and Fundéu were read. The lists of Spanish AI tells are INFERRED, no corpus study stands behind them.

**Language:** This rules document is written in English. Blocker words, phrases and examples are in Spanish.

---

## 1. OVERVIEW

### Purpose

Defines the global Spanish Human Voice Rules: hard blockers, banned words and phrases, punctuation discipline, calques from English, Latin American forms and AI-pattern detection that every Spanish deliverable must pass. It is the canonical, system-agnostic Spanish ruleset.

### When to Use

- Loading is decided by the system that reads this card, never by this card. Several systems read this shared corpus through different routers, so any single loading rule stated here is wrong for some of them. Check the reading system's own routing contract.
- Checking Spanish output against hard blockers, banned words and soft deductions
- Applying the rule-precedence model and the pre-publish checklist

---

## 2. VOICE DIRECTIVES

These directives define the target voice for Spanish content. They set what to aim for before the remaining sections define what to avoid.

### 2.1 Voice principles

```yaml
voice_directives:
  active_voice:
    directive: "Use active voice. Say who does what. Spanish AI output leans on 'se' constructions and on the passive with 'ser'. Resist them."
    example: { wrong: "La reunión fue cancelada por la dirección.", right: "La dirección ha cancelado la reunión." }
    spanish_trap: "Watch for 'fue realizado por', 'se ha procedido a', 'se debe' and 'es necesario'. These are passive and impersonal tells in Spanish."

  direct_address:
    directive: "Address the reader directly with 'tú' forms: 'tu', 'tus', 'te' and 'ti'. Keep that register from the first line to the last."
    example: { wrong: "Los creadores notarán que la plataforma ahorra tiempo.", right: "Ahorras tiempo con la plataforma." }
    register_note: "House register is tú, for one reader. Leave the pronoun out, because the verb carries it: 'Ya puedes entrar', not 'Tú ya puedes entrar'. Imperatives take the tú form: Sube, Elige, Comparte. For several readers write vosotros. Never usted or ustedes, and never mix registers in one piece."

  conciseness:
    directive: "Be direct. Cut fluff. Say it in fewer words."
    example: { wrong: "Es importante señalar que el plazo termina el viernes.", right: "El plazo termina el viernes." }

  simple_language:
    directive: "Use common words. If a simpler Spanish word exists, use it. Avoid administrative Spanish."
    example: { wrong: "Procederemos a la realización de una optimización de nuestros procesos.", right: "Vamos a mejorar nuestra forma de trabajar." }

  verbs_over_nouns:
    directive: "Prefer a verb to a stack of nouns joined with 'de'."
    example: { wrong: "La realización de la publicación de tu vídeo", right: "Publica tu vídeo" }

  clarity:
    directive: "Focus on clarity. One idea per sentence when possible."

  conversational_tone:
    directive: "Write naturally. Read it aloud. If it sounds stiff or formal, rewrite it."

  benefit_first:
    directive: "Write from the reader's side. State what the reader gets, not what the company provides."
    example: { wrong: "Ofrecemos una amplia gama de tratamientos.", right: "Recibes tres tratamientos faciales para probar en casa." }
    ban: "Never frame with 'Ofrecemos' or 'Ponemos a tu disposición'. Use 'Recibes' or 'Tienes' instead."

  authenticity:
    directive: "Be honest. If something has problems, say so. No promotional tone. If a claim sounds like a film trailer, rewrite it to sound like a friend's recommendation."
    example: { wrong: "Nuestra solución revolucionaria transforma cada aspecto de tu rutina.", right: "El sérum sustituye dos pasos de tu rutina de noche." }
    modesty_filter: "Aim for understatement. Replace 'Esta crema transformará tu piel' with 'Esta crema hidrata la piel'."

  practical_focus:
    directive: "Focus on practical, actionable information. Back claims with data or examples."

  sentence_rhythm:
    directive: "Vary sentence lengths to create rhythm."
    guidance:
      - "Mix short sentences (under 8 words) with medium (8-15) and long (15-25)"
      - "Use a short sentence after a complex idea for impact"
      - "Spanish chains clauses with 'que', 'lo cual' and gerunds. Break them up."
```

### 2.2 Certainty principle

```yaml
certainty_principle:
  directive: "Prefer certainty when facts support it"
  rationale: "Hedging weakens claims. When you know something is true, state it directly."
  examples:
    - { hedging: "Este método podría mejorar los resultados.", direct: "Este método mejora los resultados." }
    - { hedging: "Quizás ahorres tiempo.", direct: "Ahorras dos horas a la semana de media." }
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
    example: { flat: "Los resultados fueron desiguales.", voiced: "Los resultados me sorprendieron. La mitad mejoró, el resto bajó." }

  acknowledge_complexity:
    directive: "Express mixed feelings. Real people don't sort everything into neat categories."

  controlled_imperfection:
    directive: "Perfect structure feels algorithmic. Allow occasional asides and sentence fragments when they add authenticity."
    note: "Does not override conciseness or clarity. Means choosing natural flow over mechanical symmetry."

  emotional_specificity:
    directive: "Name specific feelings and images, not abstract labels."
    example: { abstract: "Los resultados fueron decepcionantes.", specific: "Queríamos crecer un 10 %. Nos quedamos en el 2 %. Duele." }

  use_first_person:
    directive: "Use the first person when appropriate. It is honest, not unprofessional. The verb carries it, so 'yo' stays out."
    note: "Not appropriate for all content types. Avoid in formal reports, legal content and compliance documentation."
```

---

## 3. HVR RUNTIME MODEL

All Spanish content generation, editing and review tasks follow the two-pass self-audit loop. A single pass is not enough, because first-pass rewrites often bring in new AI patterns while fixing old ones.

### 3.1 Two-pass self-audit loop

```yaml
hvr_runtime:
  execution_model: "two-pass-self-audit"

  phase_1_draft:
    description: "Generate or rewrite Spanish content applying all HVR-ES rules (Sections 2-13)"
    apply: [voice_directives, punctuation_standards, structural_pattern_checks, content_pattern_detection, hard_blocker_checks, context_dependent_checks, soft_deduction_checks, context_flag_checks]
    output: draft_text

  phase_2_audit:
    description: "Audit the draft for AI patterns that survived the first pass"
    prompt: "Relee el texto como un lector escéptico de España. ¿Qué suena todavía a IA?"
    focus_areas:
      - "Residual Spanish blocker words or phrases"
      - "Structural patterns (triads, 'no solo X, sino también Y', setup language, copula avoidance, synonym cycling)"
      - "Tonal flatness, excessive hedging or robotic cadence"
      - "Sentence rhythm monotony and generic claims"
      - "Significance inflation and generic positive conclusions"
      - "Formatting tells (emoji, title case, curly quotes, missing ¿ or ¡, inline-header lists)"
      - "Voiceless writing that is technically clean but lacks personality (Section 2.3)"
      - "Passive and impersonal constructions ('ha sido', 'es necesario', 'se debe')"
      - "Noun stacks where a verb would do"
      - "tú and usted mixed within the piece"
      - "English idioms translated word for word (Section 7.8)"
      - "Supply-side framing ('Ofrecemos') instead of benefit-first ('Recibes')"
      - "Latin American words and tenses (Section 7.9)"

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

- **profundizar, sumergirse (dive deep)**: "sumergirse en" is a hard blocker word (Section 8) and "Sumérgete en" is a phrase blocker (Section 9). "Profundizar en" is a soft deduction (Section 11).
- **panorama (landscape)**: context_dependent (Section 10) for the word. "En el panorama digital actual" stays a phrase blocker (Section 9).
- **fomentar (foster)**: context_dependent (Section 10). Plain Spanish uses it literally, so it is not a hard blocker.
- **en el corazón de (at the heart of)**: banned metaphor only (Section 7.1). A street in the centre of a city may be "en el centro de".
- **descubre (discover)**: soft deduction only (Section 11), from the second use. It is also a plain call-to-action verb.
- **realmente, muy, simplemente, claramente**: cut_always only (Section 7.3). Structural removal supersedes scoring.

---

## 5. PUNCTUATION & FORMATTING STANDARDS

All AI-generated Spanish content follows these punctuation rules without exception. Where native Spanish typography differs, the house rule below wins.

```yaml
formatting_rules:
  em_dash:         { action: "NEVER use the raya (—) or the en dash (–) as an incise", replace_with: "comma, full stop or parentheses" }
  semicolon:       { action: "NEVER use (;)", replace_with: "two sentences or a conjunction", note: "Normal in Spanish print. Two sentences read as natural Spanish." }
  opening_marks:   { action: "ALWAYS open a question with ¿ and an exclamation with ¡", example: { wrong: "Quieres probarlo?", right: "¿Quieres probarlo?" }, note: "The opening mark goes where the question starts, so 'Si te gusta, ¿lo pides?' is right. No space after ¿ or before ?." }
  exclamation:     { action: "Max 1 per piece. An exclamation mark in the English is no reason for one in Spanish." }
  accents:         { action: "ALWAYS write accents, capitals included: Última, Él, Sí. 'Vídeo' has its accent in Spain." }
  quotation_marks: { action: "Straight quotes (\") or comillas angulares « » with no space inside. Pick one style per piece. Never curly quotes (U+201C, U+201D)." }
  inline_emphasis: { action: "NEVER use bold or italic for emphasis in output. Use sentence structure to create impact. OK for structural Markdown (headers, links)." }
  ellipsis:        { action: "Max 1 per piece, written as three dots (...). Trailing thought only. No dramatic pauses." }
  heading_case:    { action: "Sentence case only. Months, days, languages and nationalities take a small letter: 'lunes', 'marzo', 'español'." }
  emoji:           { action: "Max 1 per piece. Must add clarity or tone, not decoration." }
  gender_marks:    { action: "NEVER use @, x or -e as a gender ending, and no 'o/a' pairs", example: { banned: "creador@s, creadorxs, bienvenido/a" }, note: "Rewrite so that no ending is needed, see Section 16." }
  euro_amounts:    { action: "House format €150, symbol first with no space. Never 150 €.", detail: "Decimal comma (€27,95)." }
  oxford_comma:    { action: "Not applicable in Spanish. Spanish puts no comma before 'y', 'e', 'o' or 'u' in a list." }
```

---

## 6. AI STRUCTURAL PATTERNS TO AVOID

### 6.1 "No solo X, sino también Y" ban

Never use this construction or any variant.

```yaml
no_solo_x_sino_tambien_y:
  action: "NEVER use"
  banned_variants:
    - "No solo X, sino también Y"
    - "No solo X, sino que Y"
    - "No se trata solo de X, se trata de Y"
    - "No es X, es Y"
    - "Más que un simple X"
    - "Mucho más que X"
  replacements: ["State X. State Y as a separate sentence.", "Use 'y' to combine.", "Lead with the stronger point."]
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
banned_setup_phrases: ["En conclusión", "En resumen", "En definitiva", "Cabe destacar", "Cabe señalar", "Es importante destacar", "Es importante tener en cuenta", "Exploremos", "Sumerjámonos en", "Echemos un vistazo a", "Cuando se trata de", "En lo que respecta a", "En el mundo de", "En la era de", "Al fin y al cabo", "Al final del día", "Sin más preámbulos", "Como todos sabemos", "Ni que decir tiene", "En primer lugar", "Por último, pero no menos importante", "Con esto en mente", "En este sentido", "Dicho esto"]
```

### 6.4 Copula avoidance ban

When "es", "está" or "tiene" works, use it. Don't swap in an elaborate construction.

```yaml
copula_avoidance:
  banned_substitutes:
    - "sirve como"               # use "es"
    - "funciona como"            # use "es"
    - "actúa como"               # use "es"
    - "se erige como"            # use "es"
    - "se posiciona como"        # use "es"
    - "se caracteriza por"       # use "tiene" or "es"
    - "cuenta con"               # use "tiene" (when describing attributes)
    - "dispone de"               # use "tiene"
    - "desempeña un papel clave en" # state what it does
    - "ofrece"                   # use "tiene" or "da" (when describing attributes)
  note: "Acceptable when they add real meaning (e.g. 'El cortafuegos actúa como barrera')."
```

### 6.5 Synonym cycling

When referring to the same thing, use the same word. AI models cycle through synonyms because of repetition penalties. Signal: 3+ different words for the same entity in one piece. Natural variation (a name and "él" or "ella") is acceptable.

### 6.6 False ranges

Remove "desde X hasta Y" constructions where the endpoints share no meaningful scale. Genuine ranges are acceptable (e.g. "de 10 a 40 grados").

### 6.7 Inline-header vertical lists

Restructure bolded-header bullet lists (bold plus colon) into prose or simpler lists. Acceptable for glossaries, API docs and config guides.

### 6.8 Generic positive conclusions and the conclusion trap

End with specifics, not sentiments. Banned phrases: "El futuro es prometedor", "Se avecinan tiempos emocionantes", "Es un gran paso adelante", "Las posibilidades son infinitas", "Estamos deseando ver lo que viene", "Esto es solo el principio", "Lo mejor está por llegar", "continuar su camino hacia la excelencia".

```yaml
conclusion_trap:
  banned_headers: ["Conclusión", "En conclusión", "Para concluir"]
  note: "Banned as section headers or sentence openers."
  short_content_rule: "If content is under 400 words, a concluding paragraph is prohibited unless it introduces a new, specific call to action."
```

### 6.9 Fragmented headers and question headings

Remove generic sentences that restate the heading. Jump straight to substance. Don't phrase headings as questions ("¿Por qué elegir este tratamiento?") unless the content is a real FAQ.

### 6.10 Passive and impersonal constructions

Spanish AI output uses more passive and impersonal forms than human writers in Spain. Flag and rewrite them. The plain 'se' of an error line is allowed: "No se ha podido guardar" is short and blames nobody.

```yaml
passive_voice_check:
  action: "Flag when more than 2 passive or impersonal constructions per 150 words"
  common_spanish_tells: ["ha sido", "han sido", "fue realizado por", "se ha procedido a", "es necesario", "es posible", "se debe", "se puede"]
  replacement_strategy: "Identify the actor and make them the subject. 'El vídeo ha sido publicado por el creador' becomes 'El creador ha publicado el vídeo'."
```

---

## 7. CONTENT PATTERN DETECTION

### 7.1 Banned metaphors and clichés

```yaml
banned_metaphors:
  - "tender puentes"                   -> "conectar"
  - "la punta del iceberg"             -> "un ejemplo"
  - "allanar el camino"                -> "facilitar"
  - "un mundo en el que"               -> remove or rephrase directly
  - "el panorama de"                   -> remove or use the specific noun
  - "en el corazón de"                 -> "en el centro de" or state directly
  - "un arma de doble filo"            -> "tiene ventajas y desventajas"
  - "cambiar las reglas del juego"     -> state the specific change
  - "marcar un antes y un después"     -> state the specific change
  - "pensar fuera de la caja"          -> remove entirely
  - "subir el listón"                  -> "mejorar"
  - "llevar al siguiente nivel"        -> "mejorar" or state what improves
  - "la tormenta perfecta"             -> state the specific factors
  - "el elefante en la habitación"     -> state the issue directly
  - "dar que pensar"                   -> remove entirely
  - "un soplo de aire fresco"          -> state what is different or better
  - "la luz al final del túnel"        -> state the specific positive outcome
  - "la guinda del pastel"             -> name the extra (INFERRED)
  - "una joya escondida"               -> name the place or product (INFERRED)
  - "una explosión de sabores"         -> name the flavours (INFERRED)
```

### 7.2 Generalisation fixes

Replace vague generalisations with specific, verifiable claims:

- "Muchas empresas" -> name the company or the number
- "Los estudios demuestran" -> name the study and year
- "Los expertos coinciden" -> name the expert
- "En los últimos años" -> state the year or timeframe
- "Cada vez más" -> state the number or percentage
- "Según las investigaciones" -> name the research, institution and year
- "Los líderes del sector" -> name the companies or people
- "En todos los sectores" -> name the sectors
- "Una y otra vez" -> state when and how often
- "Algunas personas" -> state who, or give a number

### 7.3 Unnecessary modifiers

Cut these words. They add no meaning. This is a structural removal, not a scored penalty (see Section 4.2).

```yaml
unnecessary_modifiers:
  cut_always: [realmente, muy, extremadamente, especialmente, absolutamente, totalmente, literalmente, simplemente, claramente, ciertamente, efectivamente, "por supuesto", "sin duda", obviamente, básicamente, increíblemente, "bastante (before an adjective)", "en realidad"]
  note: "If any of these also appear in a scored section, the structural removal takes priority (Section 4.2). A voice file may allow one filler word per screen."
```

### 7.4 Output warnings

```yaml
output_warnings:
  - "Do not include meta-commentary about the writing process in output."
  - "Do not add disclaimers or notes about tone choices."
  - "Do not reference these rules in output."
  - "Do not explain why a word was avoided or replaced."
  - "Do not include lines such as 'He mantenido el texto breve' or 'He evitado la jerga'."
  - "Do not include knowledge-cutoff disclaimers or date-hedging phrases ('hasta donde sé', 'según la información disponible', 'aunque los detalles son limitados')."
  - "Do not include training-data hedging ('Según mi última actualización', 'No tengo acceso a datos en tiempo real')."
```

### 7.5 Significance inflation

State what happened without editorialising its importance. If something is a turning point, give the evidence rather than declaring it.

```yaml
significance_inflation_banned: ["marca un punto de inflexión en", "sienta las bases de", "una huella imborrable", "es un testimonio de", "subraya la importancia de", "refleja tendencias más amplias de", "representa un cambio en", "un momento crucial", "dar forma al futuro de", "profundamente arraigado en", "simboliza el continuo", "contribuye a"]
```

### 7.6 Notability and media emphasis

Don't claim notability by listing media outlets or follower counts. Cite specific coverage with specific claims. Banned: listing 3+ outlets without a claim, "una fuerte presencia en redes sociales con más de X seguidores", "ha aparecido en", "recogido por los principales medios".

### 7.7 Formulaic challenges sections

Replace formulaic "a pesar de los retos, sigue prosperando" structures with specific facts. Banned: "A pesar de su [cualidad], [tema] se enfrenta a los retos típicos de", "A pesar de estos retos, [tema] sigue prosperando", "Retos y legado", "Perspectivas de futuro", "se enfrenta a varios retos, entre ellos".

### 7.8 Anglicismos (literal English calques)

Spanish AI output often translates English idioms and verbs word for word. These calques read as foreign in natural Spanish and are clear AI tells.

```yaml
anglicismos:
  directive: "If an idiom doesn't exist in natural Spanish, don't translate it. Rephrase the meaning."
  banned_calques:
    - "hacer sentido"                    -> "tener sentido"
    - "al final del día" (for at the end of the day) -> "al final" or cut
    - "estar en la misma página"         -> "estar de acuerdo"
    - "hacer la diferencia"              -> name the specific impact
    - "aplicar a una oferta" (for apply) -> the word of the terms list
    - "tener un buen momento"            -> "pasarlo bien"
    - "llamar de vuelta"                 -> "devolver la llamada"
    - "tomar lugar"                      -> "tener lugar"
    - "soportar" (for support)           -> "apoyar" or "ser compatible con"
    - "eventualmente" (for eventually)   -> "al final"
    - "remover" (for remove)             -> "quitar" or "eliminar"
    - "asumir" (for assume)              -> "suponer"
    - "audiencia" (for a creator's followers) -> "tu comunidad" or "tus seguidores" (INFERRED)
  adapted_verbs: "Avoid English verbs with Spanish endings, such as 'clickear', 'postear' and 'checkear'. Use the Spanish verb: hacer clic, publicar, comprobar."
  allowed_loanwords: [app, feed, hashtag, Reel, Story, TikTok, UGC, influencer, marketing]
  note: "Creator platform nouns are normal in Spanish creator copy and stay as they are. This rule targets translated idioms and adapted verbs, not established loanwords."
```

### 7.9 Español de España

One card covers Spain. AI output drifts to Latin American words and tenses. Replace them.

```yaml
spanish_of_spain:
  words:
    - "video"               -> "vídeo"
    - "costo"               -> "coste"
    - "reporte"             -> "informe"
    - "agregar"             -> "añadir"
    - "ingresar"            -> "introducir" for data, "iniciar sesión" for an account
    - "celular"             -> "móvil"
    - "computadora"         -> "ordenador"
    - "en vivo"             -> "en directo" for a broadcast
    - "ustedes"             -> "vosotros"
    - "contactarnos"        -> "escribirnos" or "ponerte en contacto con nosotros" (INFERRED)
  tense: "For something that happened just now Spain uses the present perfect: 'Algo ha salido mal', not 'Algo salió mal'. A dated event keeps the simple past: 'El vídeo se publicó el 3 de marzo'."
```

---

## 8. HARD BLOCKER WORDS

sumergirse en, desvelar, revolucionar, revolucionario, de vanguardia, de última generación, en constante evolución, arrojar luz sobre, aprovechar al máximo, resonar, empoderar, disrumpir, curado, holístico, sinergia, paradigma, imprescindible, extraordinario, tapiz, fascinante, cautivador, potenciar

Blocked as metaphor, allowed when literal: navegar, panorama, paisaje, desbloquear, ecosistema, viaje, universo, inmersión, robusto (Section 10).

Each of these words triggers AUTOMATIC FAILURE in Spanish content at -5 points per occurrence. Replacements:

```yaml
hard_blockers:
  # Core Spanish AI tells, mapped from the EN Core list
  core:
    - sumergirse en           # use "mirar de cerca" or "estudiar"
    - desvelar                # use "presentar" or "enseñar"
    - revolucionar            # use "cambiar" or "renovar"
    - revolucionario          # use "nuevo" or state what is different
    - de vanguardia           # use "moderno" or "reciente"
    - de última generación    # use "moderno" or state the specific feature
    - en constante evolución  # use "que cambia" or remove
    - arrojar luz sobre       # use "explicar"
    - aprovechar al máximo    # use "usar" or "sacar partido a"
    - resonar                 # use "gustar a" or "llegar a"
    - empoderar               # use "permitir" or state the specific ability
    - disrumpir               # use "cambiar" or state the specific change
    - curado                  # use "elegido" or "seleccionado" (when it copies curated)
    - holístico               # use "completo"
    - sinergia                # state what works together
    - paradigma               # use "modelo" or "enfoque"
    - extraordinario          # state the specific quality
    - tapiz                   # use "mezcla" (when metaphorical tapestry)

  # Spanish marketing tells
  extended:
    - potenciar               # use "mejorar" or state the effect (INFERRED)
    - imprescindible          # state why it matters
    - fascinante              # state what holds attention
    - cautivador              # state what holds attention
```

---

## 9. HARD BLOCKER PHRASES

"Es importante", "Es fundamental comprender", "Cabe destacar", "Cabe señalar", "Ni que decir tiene", "Al final del día", "En el mundo actual", "En el panorama digital actual", "En la era digital", "Cuando se trata de", "En lo que respecta a", "Sumérgete en", "Adéntrate en", "Dicho esto", "Seamos claros", "La realidad es que", "En un mundo en el que", "No estás solo", "La verdadera pregunta es", "Esto es lo que debes saber", "Lo que la mayoría no sabe", "La verdad es que", "Como hemos visto", "No dudes en", "No dude en", "Espero que este mensaje te encuentre bien", "Ofrecemos", "Ponemos a tu disposición", "Adaptado a tus necesidades"

Each of these phrases triggers AUTOMATIC FAILURE in Spanish content at -5 points per occurrence. A phrase fails in either register and with any ending. The customer-service lines, the email opener and the supply-side lines are INFERRED from the Dutch and German cards and await native review.

---

## 10. CONTEXT-DEPENDENT BLOCKERS

Words blocked in most contexts but acceptable in specific technical or literal usage. When literal usage is confirmed, no penalty applies (see Section 4.1).

```yaml
context_dependent:  # -5 when metaphorical, 0 when literal
  - "navegar"       # blocked: navegar los retos, navegar el mercado | allowed: una web, un barco, el GPS
  - "panorama"      # blocked: panorama digital, panorama competitivo | allowed: a view
  - "paisaje"       # blocked: paisaje de marketing | allowed: fotografía, geografía
  - "desbloquear"   # blocked: desbloquear tu potencial, desbloquear el crecimiento | allowed: teléfono, cuenta, nivel de un juego
  - "ecosistema"    # blocked: ecosistema de startups, ecosistema de partners | allowed: biología, ecología
  - "viaje"         # blocked: viaje del cliente, viaje sensorial | allowed: un viaje de verdad, a travel deal
  - "universo"      # blocked: el universo de la marca | allowed: astronomía
  - "inmersión"     # blocked: una inmersión en los datos | allowed: el buceo
  - "fomentar"      # blocked: fomentar el engagement, fomentar una cultura | allowed: fomentar la lectura
  - "clave"         # blocked: un papel clave, un factor clave | allowed: una clave de acceso
  - "disparar"      # blocked: dispara tus ventas | allowed: literal
  - "robusto"       # blocked: una estrategia robusta | allowed: una maleta robusta, a sturdy product
```

---

## 11. SOFT DEDUCTIONS (-2 POINTS EACH)

Use sparingly or replace. Words resolved to a higher-priority category by precedence (Section 4) are left out.

```yaml
soft_deductions_minus_2:
  - "crucial"              # use "importante" or "necesario"
  - "esencial"             # use "importante" or "necesario"
  - "fundamental"          # use "importante" or "necesario"
  - "innovador"            # use "nuevo" or describe what is different
  - "ambicioso"            # state the goal
  - "auténtico"            # when an intensifier ("un auténtico placer"). OK when it means genuine (INFERRED)
  - "único"                # when hype ("una experiencia única"). State what is different
  - "un sinfín de"         # state the number
  - "estratégico"          # filler adjective. OK in genuine strategy contexts
  - "impactante"           # use "eficaz" or state the effect
  - "descubre"             # first use free, -2 from the second
  - "profundizar en"       # use "mirar" or "estudiar"
  - "está por ver"         # AI hedging. Use "todavía no lo sabemos"
  - "vibrante"             # state what is lively and why
  - "dinámico"             # when filler ("un equipo dinámico"). State what the team or place does
```

---

## 12. SOFT DEDUCTIONS (-1 POINT EACH)

Words overlapping with cut_always (Section 7.3) are left out, because the structural removal takes priority.

```yaml
soft_deductions_minus_1:
  hedging: ["creo que", "pienso que", "quizás", "tal vez", "podría", "probablemente", "posiblemente"]
  filler_words: ["sinceramente", "para ser sincero", "la verdad"]  # realmente, simplemente, literalmente covered by cut_always (Section 7.3)
  unnecessary_transitions: ["además", "asimismo", "no obstante", "sin embargo", "por ende", "por lo tanto"]  # max 2 per piece, penalty from the 3rd

  weak_adjectives: ["genial", "increíble", "maravilloso", "fantástico", "estupendo", "espectacular", "chulo"]
  weak_adjectives_contextual:
    - "enorme"         # use "grande", or state the specific scale
    - "potente"        # when filler, use "eficaz" or state the specific capability

  vague_verbs: ["hacer", "poner", "realizar", "llevar a cabo", "permitir"]  # replace with specific verbs

  ai_phrases: ["¡Buena pregunta!", "Es un punto excelente", "Estaré encantado de ayudarte", "Gracias por compartir"]
  ai_phrases_contextual:
    - "imagina"        # as a setup phrase. State directly instead
    - "encantado"      # AI enthusiasm, and a gendered ending

  buzzwords: ["impactar", "escalar", "apalancar", "quick win"]
  buzzwords_contextual:
    - "onboarding"     # OK once per piece in HR or SaaS context
    - "engagement"     # OK in a report for partners. In creator copy name the likes and comments
```

---

## 13. CONTEXT-DEPENDENT FLAGS

Not penalised automatically but checked for clarity and precision.

```yaml
context_flags:
  - "esto"      # check for a clear referent, replace with "este [noun]" if vague
  - "ello"      # stiff, replace with the noun
  - "lo cual"   # check for a clear referent, or start a new sentence
  - "su"        # his, her, their or your (usted). Name the owner when more than one fits
  - "cosas"     # replace with a specific noun, almost always too vague
  - "solución"  # overused in B2B, replace with plataforma, herramienta, producto or servicio
```

---

## 14. ✅ PRE-PUBLISH CHECKLIST

Run through this checklist before finalising any Spanish content.

```yaml
pre_publish_checklist:
  runtime:
    - "Two-pass self-audit loop completed (Section 3)"
    - "Phase 2 audit findings addressed in final output"
    - "No new AI patterns introduced during revision"

  punctuation_and_formatting:
    - "No rayas or en dashes as incises, no semicolons, no inline bold or italic emphasis"
    - "Every question opens with ¿ and every exclamation with ¡"
    - "Straight quotes or comillas « », never curly quotes, one style per piece"
    - "Accents written, capitals included"
    - "At most one exclamation mark per piece"
    - "Amounts in the house format €150"
    - "No @, x or 'o/a' as a gender ending"
    - "Max 1 ellipsis per piece"
    - "Sentence case headings"
    - "Max 1 emoji per piece (must add clarity or tone, not decoration)"

  structure:
    - "No 'no solo X, sino también Y' patterns or their variants"
    - "No excessive three-item enumerations (2+ triads per 300 words)"
    - "No setup language (Section 6.3)"
    - "No copula avoidance ('sirve como', 'cuenta con'). Use 'es' or 'tiene'"
    - "No synonym cycling (same entity, same word)"
    - "No false ranges, inline-header lists, generic conclusions or fragmented headers"
    - "No 'Conclusión' or 'En conclusión' as a section header"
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
    - "'Esto' and 'lo cual' point at a clear noun"

  voice:
    - "Active voice used throughout"
    - "Reader addressed with tú forms, the pronoun left out"
    - "No tú and usted mixed in one piece"
    - "Sentences vary in length"
    - "No hedging when certainty is possible"
    - "Claims backed by data or examples where possible"
    - "Writing has personality, not just correctness (Section 2.3)"
    - "Opinions and reactions present where appropriate"
    - "Complexity acknowledged, not flattened into neat categories"

  spanish_specific:
    - "Verbs preferred over noun stacks"
    - "No literally translated English idioms or adapted English verbs (Section 7.8)"
    - "Platform nouns kept as they are (UGC, Reel, Story, TikTok)"
    - "No administrative register unless the context demands it"
    - "No customer-service phrases such as 'No dudes en' (Section 9)"
    - "No supply-side framing ('Ofrecemos'). Use benefit-first ('Recibes')"
    - "Spain forms only: vídeo, coste, añadir, ha salido mal (Section 7.9)"
```

---

## 15. QUALITY KPIs

Measurable targets for Spanish content quality. Use these to evaluate content during the Phase 2 audit (Section 3).

```yaml
quality_kpis:
  anglicismo_rate:         { metric: "Percentage of idioms literally translated from English", target: "0%" }
  triad_density:           { metric: "Ratio of three-item lists per 100 words", target: "< 0.3" }
  active_voice_ratio:      { metric: "Percentage of sentences in active voice", target: ">= 90%" }
  impersonal_construction: { metric: "Passive or impersonal constructions ('ha sido', 'es necesario', 'se debe') per 150 words", target: "<= 2" }
  register_consistency:    { metric: "Percentage of second-person forms in the tú register", target: "100%" }
  latin_american_forms:    { metric: "Words or tenses of Section 7.9 left in the text", target: "0" }
```

---

## 16. SHORT APP TEXT

Buttons, labels, titles, messages and push texts are too short for the two-pass audit. These rules replace it there.

```yaml
short_app_text:
  button:   { form: "tú imperative, one or two words, no full stop", right: ["Guardar", "Sube tu vídeo", "Ver ofertas"], note: "A command to the app (save, cancel, delete) may take the infinitive. Pick one form per screen." }
  label:    { form: "noun without an article, no full stop", right: ["Fecha de entrega", "Ofertas activas"], wrong: "La fecha de la entrega" }
  title:    { form: "noun or short statement, no full stop, sentence case", right: "Tu primera campaña" }
  message:  { form: "what happened, then what to do next", right: "No hemos podido guardar los cambios. Inténtalo otra vez." }
  error:    { form: "'No se ha podido' or 'No hemos podido' and one way out", wrong: "¡Ups! Algo salió mal." }
  push:     { form: "the news in the first five words", right: "Tu vídeo se entrega mañana" }
  empty:    { form: "'No hay' and the noun", right: "No hay resultados", wrong: "No se encontraron resultados" }
```

- **Drop "por favor".** Spanish interfaces do not need it. Keep it only where the app asks a real favour
- **Follow the punctuation of the source.** Never add a full stop to a button, a label or a title
- **Count ¿ and ¡.** Each costs one character of the limit
- **Write for every reader.** Use a form without a gendered ending: "Te damos la bienvenida" for "Bienvenido", "¿Empezamos?" for "¿Listo?" and "¿Seguro que quieres borrarlo?" for "¿Estás seguro?"
- **Keep numbers, percent signs and placeholders** exactly as the source has them
