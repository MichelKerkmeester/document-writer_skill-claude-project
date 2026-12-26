---
title: "Rules - Human Voice - PT"
description: "European Portuguese Human Voice hard blockers and structural rules every deliverable must pass."
trigger_phrases:
  - "portuguese human voice rules"
  - "regras de voz humana"
  - "palavras proibidas"
  - "deteção de padrões de ia"
  - "pre-publish checklist"
importance_tier: critical
contextType: general
version: 0.100.0.0
---

# Rules - Human Voice - PT

The Human Voice Rules - PT (HVR-PT) set the writing standard for all AI-generated Portuguese content. They remove detectable AI patterns in Portuguese, hold the house punctuation and make every piece read as if a professional from Portugal wrote it. This document is the canonical, system-agnostic ruleset for European Portuguese. Individual content systems inherit these rules and may extend them with system-specific overrides.

**Review status:** awaiting native review. No reviewer from Portugal has checked this card yet. The entries marked INFERRED or UNVERIFIED are the ones to check first.

**Sources:** the hard-blocker words map the English list, and the frame follows the Portuguese card. The Portugal forms in Section 7.9 come from language research, where the Microsoft guide for Portugal was read. The lists of Portuguese AI tells are INFERRED, no corpus study stands behind them.

**Language:** This rules document is written in English. Blocker words, phrases and examples are in European Portuguese, in the spelling of the 1990 agreement.

---

## 1. OVERVIEW

### Purpose

Defines the global Portuguese Human Voice Rules: hard blockers, banned words and phrases, punctuation discipline, calques from English, Brazilian forms and AI-pattern detection that every Portuguese deliverable must pass. It is the canonical, system-agnostic Portuguese ruleset.

### When to Use

- Loading is decided by the system that reads this card, never by this card. Several systems read this shared corpus through different routers, so any single loading rule stated here is wrong for some of them. Check the reading system's own routing contract.
- Checking Portuguese output against hard blockers, banned words and soft deductions
- Applying the rule-precedence model and the pre-publish checklist

---

## 2. VOICE DIRECTIVES

These directives define the target voice for Portuguese content. They set what to aim for before the remaining sections define what to avoid.

### 2.1 Voice principles

```yaml
voice_directives:
  active_voice:
    directive: "Use active voice. Say who does what. Portuguese AI output leans on 'foi' and 'é' passives. Resist them."
    example: { wrong: "A reunião foi cancelada pela direção.", right: "A direção cancelou a reunião." }
    portuguese_trap: "Watch for 'foi realizado por', 'é necessário', 'deve-se' and 'procedeu-se a'. These are passive and impersonal tells in Portuguese."

  direct_address:
    directive: "Address the reader directly. Informal copy uses tu forms: 'teu', 'tua', 'te' and 'contigo'. Neutral copy uses the third person without a pronoun, with 'o seu' and 'a sua' only where needed."
    example: { wrong: "Os criadores vão notar que a plataforma poupa tempo.", right: "Poupas tempo com a plataforma." }
    register_note: "Never write você. It sounds Brazilian, and in Portugal it can come across as rude (INFERRED). Leave tu out as well, because the verb carries it: 'Já podes entrar'. Informal imperatives: Carrega, Escolhe, Partilha. Neutral imperatives: Carregue, Escolha, Partilhe. The reading system picks the register, and one piece never mixes the two."

  conciseness:
    directive: "Be direct. Cut fluff. Say it in fewer words."
    example: { wrong: "É importante notar que o prazo termina na sexta-feira.", right: "O prazo termina na sexta-feira." }

  simple_language:
    directive: "Use common words. If a simpler Portuguese word exists, use it. Avoid administrative Portuguese."
    example: { wrong: "Procederemos à realização de uma otimização dos nossos processos.", right: "Vamos melhorar a nossa forma de trabalhar." }

  verbs_over_nouns:
    directive: "Prefer a verb to a stack of nouns joined with 'de'."
    example: { wrong: "A realização da publicação do teu vídeo", right: "Publica o teu vídeo" }

  clarity:
    directive: "Focus on clarity. One idea per sentence when possible."

  conversational_tone:
    directive: "Write naturally. Read it aloud. If it sounds stiff or formal, rewrite it."

  benefit_first:
    directive: "Write from the reader's side. State what the reader gets, not what the company provides."
    example: { wrong: "Oferecemos uma vasta gama de tratamentos.", right: "Recebes três tratamentos de rosto para experimentar em casa." }
    ban: "Never frame with 'Oferecemos' or 'Disponibilizamos'. Use 'Recebes' or 'Tens' instead."

  authenticity:
    directive: "Be honest. If something has problems, say so. No promotional tone. If a claim sounds like a film trailer, rewrite it to sound like a friend's recommendation."
    example: { wrong: "A nossa solução revolucionária transforma cada aspeto da tua rotina.", right: "O sérum substitui dois passos da tua rotina da noite." }
    modesty_filter: "Aim for understatement. Replace 'Este creme vai transformar a tua pele' with 'Este creme hidrata a pele'."

  practical_focus:
    directive: "Focus on practical, actionable information. Back claims with data or examples."

  sentence_rhythm:
    directive: "Vary sentence lengths to create rhythm."
    guidance:
      - "Mix short sentences (under 8 words) with medium (8-15) and long (15-25)"
      - "Use a short sentence after a complex idea for impact"
      - "Portuguese chains clauses with 'que' and 'o qual'. Break them up."
```

### 2.2 Certainty principle

```yaml
certainty_principle:
  directive: "Prefer certainty when facts support it"
  rationale: "Hedging weakens claims. When you know something is true, state it directly."
  examples:
    - { hedging: "Este método poderá melhorar os resultados.", direct: "Este método melhora os resultados." }
    - { hedging: "Talvez poupes tempo.", direct: "Poupas em média duas horas por semana." }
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
    example: { flat: "Os resultados foram desiguais.", voiced: "Os resultados surpreenderam-me. Metade melhorou, o resto desceu." }

  acknowledge_complexity:
    directive: "Express mixed feelings. Real people don't sort everything into neat categories."

  controlled_imperfection:
    directive: "Perfect structure feels algorithmic. Allow occasional asides and sentence fragments when they add authenticity."
    note: "Does not override conciseness or clarity. Means choosing natural flow over mechanical symmetry."

  emotional_specificity:
    directive: "Name specific feelings and images, not abstract labels."
    example: { abstract: "Os resultados foram dececionantes.", specific: "Queríamos crescer 10%. Ficámos nos 2%. Custa." }

  use_first_person:
    directive: "Use the first person when appropriate. It is honest, not unprofessional. The verb carries it, so 'eu' stays out."
    note: "Not appropriate for all content types. Avoid in formal reports, legal content and compliance documentation."
```

---

## 3. HVR RUNTIME MODEL

All Portuguese content generation, editing and review tasks follow the two-pass self-audit loop. A single pass is not enough, because first-pass rewrites often bring in new AI patterns while fixing old ones.

### 3.1 Two-pass self-audit loop

```yaml
hvr_runtime:
  execution_model: "two-pass-self-audit"

  phase_1_draft:
    description: "Generate or rewrite Portuguese content applying all HVR-PT rules (Sections 2-13)"
    apply: [voice_directives, punctuation_standards, structural_pattern_checks, content_pattern_detection, hard_blocker_checks, context_dependent_checks, soft_deduction_checks, context_flag_checks]
    output: draft_text

  phase_2_audit:
    description: "Audit the draft for AI patterns that survived the first pass"
    prompt: "Relê o texto como um leitor português cético. O que ainda soa a IA?"
    focus_areas:
      - "Residual Portuguese blocker words or phrases"
      - "Structural patterns (triads, 'não só X, mas também Y', setup language, copula avoidance, synonym cycling)"
      - "Tonal flatness, excessive hedging or robotic cadence"
      - "Sentence rhythm monotony and generic claims"
      - "Significance inflation and generic positive conclusions"
      - "Formatting tells (emoji, title case, curly quotes, inline-header lists)"
      - "Voiceless writing that is technically clean but lacks personality (Section 2.3)"
      - "Passive and impersonal constructions ('foi', 'é necessário', 'deve-se')"
      - "Noun stacks where a verb would do"
      - "tu forms and third person forms mixed within the piece, or any você"
      - "English idioms translated word for word (Section 7.8)"
      - "Supply-side framing ('Oferecemos') instead of benefit-first ('Recebes')"
      - "Brazilian words and grammar (Section 7.9)"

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

- **mergulhar (dive)**: "mergulhar em" is a hard blocker word (Section 8) and "Mergulha em" is a phrase blocker (Section 9). A real dive is literal and allowed.
- **panorama (landscape)**: context_dependent (Section 10) for the word. "No panorama digital atual" stays a phrase blocker (Section 9).
- **promover (foster)**: context_dependent (Section 10). Plain Portuguese uses it literally, so it is not a hard blocker.
- **no coração de (at the heart of)**: banned metaphor only (Section 7.1). For a place write "no centro de".
- **descobre, descubra (discover)**: soft deduction only (Section 11), from the second use. It is also a plain call-to-action verb.
- **realmente, muito, simplesmente, claramente**: cut_always only (Section 7.3). Structural removal supersedes scoring.

---

## 5. PUNCTUATION & FORMATTING STANDARDS

All AI-generated Portuguese content follows these punctuation rules without exception. Where native Portuguese typography differs, the house rule below wins.

```yaml
formatting_rules:
  em_dash:         { action: "NEVER use the travessão (—) or the en dash (–) as an incise", replace_with: "comma, full stop or parentheses" }
  semicolon:       { action: "NEVER use (;)", replace_with: "two sentences or a conjunction", note: "Normal in Portuguese print. Two sentences read as natural Portuguese." }
  spelling:        { action: "ALWAYS use the 1990 agreement in its Portugal form", example: { right: "ação, ótimo, receção, facto, contacto, equipa", wrong: "acção, óptimo, recepção, fato, contato, equipe" } }
  pronoun_place:   { action: "In a plain main clause the pronoun follows the verb with a hyphen", example: { right: "Enviámos-te um código", wrong: "Te enviamos um código" }, note: "After não, já, que, também and question words it goes before the verb: 'Não te preocupes'." }
  exclamation:     { action: "Max 1 per piece. An exclamation mark in the English is no reason for one in Portuguese." }
  quotation_marks: { action: "Straight quotes (\") or aspas angulares « » with no space inside. Pick one style per piece. Never curly quotes (U+201C, U+201D)." }
  inline_emphasis: { action: "NEVER use bold or italic for emphasis in output. Use sentence structure to create impact. OK for structural Markdown (headers, links)." }
  ellipsis:        { action: "Max 1 per piece, written as three dots (...). Trailing thought only. No dramatic pauses." }
  heading_case:    { action: "Sentence case only. Months, days, languages and nationalities take a small letter: 'segunda-feira', 'março', 'português'." }
  emoji:           { action: "Max 1 per piece. Must add clarity or tone, not decoration." }
  gender_marks:    { action: "NEVER use @, x or -e as a gender ending, and no 'o/a' pairs", example: { banned: "criador@s, bem-vindx, bem-vindo/a" }, note: "Rewrite so that no ending is needed, see Section 16." }
  euro_amounts:    { action: "House format €150, symbol first with no space. Never 150 €.", detail: "Decimal comma (€27,95)." }
  oxford_comma:    { action: "Not applicable in Portuguese. Portuguese puts no comma before 'e' or 'ou' in a list." }
```

---

## 6. AI STRUCTURAL PATTERNS TO AVOID

### 6.1 "Não só X, mas também Y" ban

Never use this construction or any variant.

```yaml
nao_so_x_mas_tambem_y:
  action: "NEVER use"
  banned_variants:
    - "Não só X, mas também Y"
    - "Não apenas X, mas também Y"
    - "Não se trata apenas de X, trata-se de Y"
    - "Não é X, é Y"
    - "Mais do que um simples X"
    - "Muito mais do que X"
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
banned_setup_phrases: ["Em conclusão", "Em resumo", "Em suma", "Vale a pena notar", "Vale ressaltar", "É importante notar", "É importante salientar", "Vamos explorar", "Mergulhemos em", "Vamos dar uma vista de olhos a", "Quando se trata de", "No que diz respeito a", "No mundo de", "Na era de", "No final do dia", "No fim de contas", "Sem mais demoras", "Como todos sabemos", "Escusado será dizer", "Em primeiro lugar", "Por último, mas não menos importante", "Com isto em mente", "Neste sentido", "Dito isto"]
```

### 6.4 Copula avoidance ban

When "é", "está" or "tem" works, use it. Don't swap in an elaborate construction.

```yaml
copula_avoidance:
  banned_substitutes:
    - "serve como"                # use "é"
    - "funciona como"             # use "é"
    - "atua como"                 # use "é"
    - "afirma-se como"            # use "é"
    - "posiciona-se como"         # use "é"
    - "caracteriza-se por"        # use "tem" or "é"
    - "conta com"                 # use "tem" (when describing attributes)
    - "dispõe de"                 # use "tem"
    - "desempenha um papel fundamental em" # state what it does
    - "oferece"                   # use "tem" or "dá" (when describing attributes)
  note: "Acceptable when they add real meaning (e.g. 'A firewall funciona como barreira')."
```

### 6.5 Synonym cycling

When referring to the same thing, use the same word. AI models cycle through synonyms because of repetition penalties. Signal: 3+ different words for the same entity in one piece. Natural variation (a name and "ele" or "ela") is acceptable.

### 6.6 False ranges

Remove "de X a Y" constructions where the endpoints share no meaningful scale. Genuine ranges are acceptable (e.g. "de 10 a 40 graus").

### 6.7 Inline-header vertical lists

Restructure bolded-header bullet lists (bold plus colon) into prose or simpler lists. Acceptable for glossaries, API docs and config guides.

### 6.8 Generic positive conclusions and the conclusion trap

End with specifics, not sentiments. Banned phrases: "O futuro é promissor", "Esperam-nos tempos entusiasmantes", "É um grande passo em frente", "As possibilidades são infinitas", "Estamos ansiosos por ver o que aí vem", "Isto é só o começo", "O melhor ainda está para vir", "continuar o caminho rumo à excelência".

```yaml
conclusion_trap:
  banned_headers: ["Conclusão", "Em conclusão", "Para concluir"]
  note: "Banned as section headers or sentence openers."
  short_content_rule: "If content is under 400 words, a concluding paragraph is prohibited unless it introduces a new, specific call to action."
```

### 6.9 Fragmented headers and question headings

Remove generic sentences that restate the heading. Jump straight to substance. Don't phrase headings as questions ("Porquê escolher este tratamento?") unless the content is a real FAQ.

### 6.10 Passive and impersonal constructions

Portuguese AI output uses more passive and impersonal forms than human writers in Portugal. Flag and rewrite them. The impersonal form of an error line is allowed: "Não foi possível guardar" is short and blames nobody.

```yaml
passive_voice_check:
  action: "Flag when more than 2 passive or impersonal constructions per 150 words"
  common_portuguese_tells: ["foi realizado por", "foram", "é necessário", "é possível", "deve-se", "pode-se", "procedeu-se a"]
  replacement_strategy: "Identify the actor and make them the subject. 'O vídeo foi publicado pelo criador' becomes 'O criador publicou o vídeo'."
```

---

## 7. CONTENT PATTERN DETECTION

### 7.1 Banned metaphors and clichés

```yaml
banned_metaphors:
  - "construir pontes"                 -> "ligar"
  - "a ponta do icebergue"             -> "um exemplo"
  - "abrir caminho"                    -> "tornar possível"
  - "um mundo em que"                  -> remove or rephrase directly
  - "o panorama de"                    -> remove or use the specific noun
  - "no coração de"                    -> "no centro de" or state directly
  - "uma faca de dois gumes"           -> "tem vantagens e desvantagens"
  - "mudar as regras do jogo"          -> state the specific change
  - "fazer a diferença"                -> name the specific impact
  - "pensar fora da caixa"             -> remove entirely
  - "elevar a fasquia"                 -> "melhorar"
  - "levar para o próximo nível"       -> "melhorar" or state what improves
  - "a tempestade perfeita"            -> state the specific factors
  - "o elefante na sala"               -> state the issue directly
  - "dá que pensar"                    -> remove entirely
  - "uma lufada de ar fresco"          -> state what is different or better
  - "a luz ao fundo do túnel"          -> state the specific positive outcome
  - "a cereja no topo do bolo"         -> name the extra (INFERRED)
  - "uma joia escondida"               -> name the place or product (INFERRED)
  - "uma explosão de sabores"          -> name the flavours (INFERRED)
```

### 7.2 Generalisation fixes

Replace vague generalisations with specific, verifiable claims:

- "Muitas empresas" -> name the company or the number
- "Os estudos mostram" -> name the study and year
- "Os especialistas concordam" -> name the expert
- "Nos últimos anos" -> state the year or timeframe
- "Cada vez mais" -> state the number or percentage
- "Segundo a investigação" -> name the research, institution and year
- "Os líderes do setor" -> name the companies or people
- "Em todos os setores" -> name the sectors
- "Vezes sem conta" -> state when and how often
- "Algumas pessoas" -> state who, or give a number

### 7.3 Unnecessary modifiers

Cut these words. They add no meaning. This is a structural removal, not a scored penalty (see Section 4.2).

```yaml
unnecessary_modifiers:
  cut_always: [realmente, muito, extremamente, especialmente, absolutamente, totalmente, literalmente, simplesmente, claramente, certamente, efetivamente, "com certeza", "sem dúvida", obviamente, basicamente, incrivelmente, "bastante (before an adjective)", "na verdade"]
  note: "If any of these also appear in a scored section, the structural removal takes priority (Section 4.2). A voice file may allow one filler word per screen."
```

### 7.4 Output warnings

```yaml
output_warnings:
  - "Do not include meta-commentary about the writing process in output."
  - "Do not add disclaimers or notes about tone choices."
  - "Do not reference these rules in output."
  - "Do not explain why a word was avoided or replaced."
  - "Do not include lines such as 'Mantive o texto curto' or 'Evitei o jargão'."
  - "Do not include knowledge-cutoff disclaimers or date-hedging phrases ('tanto quanto sei', 'com base na informação disponível', 'embora os detalhes sejam limitados')."
  - "Do not include training-data hedging ('Na minha última atualização', 'Não tenho acesso a dados em tempo real')."
```

### 7.5 Significance inflation

State what happened without editorialising its importance. If something is a turning point, give the evidence rather than declaring it.

```yaml
significance_inflation_banned: ["marca um ponto de viragem em", "lança as bases de", "uma marca indelével", "é um testemunho de", "sublinha a importância de", "reflete tendências mais amplas de", "representa uma mudança em", "um momento crucial", "moldar o futuro de", "profundamente enraizado em", "simboliza o contínuo", "contribui para"]
```

### 7.6 Notability and media emphasis

Don't claim notability by listing media outlets or follower counts. Cite specific coverage with specific claims. Banned: listing 3+ outlets without a claim, "uma forte presença nas redes sociais com mais de X seguidores", "foi destaque em", "noticiado pelos principais meios de comunicação".

### 7.7 Formulaic challenges sections

Replace formulaic "apesar dos desafios, continua a prosperar" structures with specific facts. Banned: "Apesar da sua [qualidade], [tema] enfrenta os desafios típicos de", "Apesar destes desafios, [tema] continua a prosperar", "Desafios e legado", "Perspetivas de futuro", "enfrenta vários desafios, incluindo".

### 7.8 Anglicismos (literal English calques)

Portuguese AI output often translates English idioms and verbs word for word. These calques read as foreign in natural Portuguese and are clear AI tells.

```yaml
anglicismos:
  directive: "If an idiom doesn't exist in natural Portuguese, don't translate it. Rephrase the meaning."
  banned_calques:
    - "no final do dia" (for at the end of the day) -> "no fundo" or cut
    - "estar na mesma página"           -> "estar de acordo"
    - "aplicar a uma oferta" (for apply) -> the word of the terms list
    - "chegar até nós" (for reach out)  -> "falar connosco" or "escrever-nos"
    - "tomar lugar"                     -> "ter lugar" or "acontecer"
    - "suportar" (for support)          -> "apoiar" or "ser compatível com"
    - "eventualmente" (for eventually)  -> "por fim"
    - "realizar" (for realise)          -> "perceber"
    - "assumir" (for assume)            -> "supor"
    - "customizar"                      -> "personalizar"
    - "definitivamente" (for definitely) -> "mesmo" or cut
    - "audiência" (for a creator's followers) -> "a tua comunidade" or "os teus seguidores" (INFERRED)
  adapted_verbs: "Avoid English verbs with Portuguese endings, such as 'postar', 'deletar' and 'printar'. Use the Portuguese verb: publicar, eliminar, fazer uma captura de ecrã."
  allowed_loanwords: [app, feed, hashtag, Reel, Story, TikTok, UGC, influencer, marketing, email]
  note: "Creator platform nouns are normal in Portuguese creator copy and stay as they are. This rule targets translated idioms and adapted verbs, not established loanwords."
```

### 7.9 Português de Portugal

One card covers Portugal. AI output drifts to Brazilian words and grammar. Replace them.

```yaml
portuguese_of_portugal:
  words:
    - "senha"               -> "palavra-passe"
    - "salvar"              -> "guardar"
    - "aplicativo"          -> "app" or "aplicação"
    - "excluir", "deletar"  -> "eliminar"
    - "contato"             -> "contacto"
    - "gerenciar"           -> "gerir"
    - "planejar"            -> "planear"
    - "login"               -> "iniciar sessão", "início de sessão"
    - "arquivo" (a file)    -> "ficheiro"
    - "equipe"              -> "equipa"
    - "cadastro"            -> "registo"
    - "usuário"             -> "utilizador"
    - "tela"                -> "ecrã"
    - "celular"             -> "telemóvel"
    - "compartilhar"        -> "partilhar"
  grammar:
    - "estamos analisando"  -> "estamos a analisar"
    - "te enviamos"         -> "enviámos-te"
    - "você"                -> the verb without a pronoun
```

---

## 8. HARD BLOCKER WORDS

mergulhar em, desvendar, revolucionar, revolucionário, de vanguarda, de última geração, em constante evolução, lançar luz sobre, tirar o máximo partido de, ressoar, empoderar, disruptivo, curado, holístico, sinergia, paradigma, imperdível, extraordinário, tapeçaria, fascinante, cativante, potenciar

Blocked as metaphor, allowed when literal: navegar, panorama, paisagem, desbloquear, ecossistema, viagem, percurso, universo, mergulho, robusto (Section 10).

Each of these words triggers AUTOMATIC FAILURE in Portuguese content at -5 points per occurrence. Replacements:

```yaml
hard_blockers:
  # Core Portuguese AI tells, mapped from the EN Core list
  core:
    - mergulhar em            # use "ver de perto" or "estudar"
    - desvendar               # use "apresentar" or "mostrar"
    - revolucionar            # use "mudar" or "renovar"
    - revolucionário          # use "novo" or state what is different
    - de vanguarda            # use "moderno" or "recente"
    - de última geração       # use "moderno" or state the specific feature
    - em constante evolução   # use "que muda" or remove
    - lançar luz sobre        # use "explicar"
    - tirar o máximo partido de # use "usar" or "aproveitar"
    - ressoar                 # use "agradar a" or "chegar a"
    - empoderar               # use "permitir" or state the specific ability
    - disruptivo              # state the specific change
    - curado                  # use "escolhido" or "selecionado" (when it copies curated)
    - holístico               # use "completo"
    - sinergia                # state what works together
    - paradigma               # use "modelo" or "abordagem"
    - extraordinário          # state the specific quality
    - tapeçaria               # use "mistura" (when metaphorical tapestry)

  # Portuguese marketing tells
  extended:
    - potenciar               # use "melhorar" or state the effect (INFERRED)
    - imperdível              # state why it matters
    - fascinante              # state what holds attention
    - cativante               # state what holds attention
```

---

## 9. HARD BLOCKER PHRASES

"É importante notar", "É fundamental compreender", "Vale ressaltar", "Vale a pena notar", "Escusado será dizer", "No final do dia", "No mundo de hoje", "No panorama digital atual", "Na era digital", "Quando se trata de", "No que diz respeito a", "Mergulha em", "Mergulhe em", "Dito isto", "Sejamos claros", "A realidade é que", "Num mundo em que", "Não estás sozinho", "A verdadeira questão é", "Eis o que precisas de saber", "O que a maioria das pessoas não sabe", "A verdade é que", "Como vimos", "Não hesites em", "Não hesite em", "Espero que esta mensagem te encontre bem", "Oferecemos", "Disponibilizamos", "Adaptado às tuas necessidades"

Each of these phrases triggers AUTOMATIC FAILURE in Portuguese content at -5 points per occurrence. A phrase fails in either register and with any ending. The customer-service lines, the email opener and the supply-side lines are INFERRED from the Dutch and German cards and await native review.

---

## 10. CONTEXT-DEPENDENT BLOCKERS

Words blocked in most contexts but acceptable in specific technical or literal usage. When literal usage is confirmed, no penalty applies (see Section 4.1).

```yaml
context_dependent:  # -5 when metaphorical, 0 when literal
  - "navegar"       # blocked: navegar os desafios, navegar o mercado | allowed: um site, um barco, o GPS
  - "panorama"      # blocked: panorama digital, panorama competitivo | allowed: a view
  - "paisagem"      # blocked: paisagem do marketing | allowed: fotografia, geografia
  - "desbloquear"   # blocked: desbloquear o teu potencial, desbloquear o crescimento | allowed: telemóvel, conta, nível de um jogo
  - "ecossistema"   # blocked: ecossistema de startups, ecossistema de parceiros | allowed: biologia, ecologia
  - "viagem"        # blocked: viagem do cliente, viagem sensorial | allowed: uma viagem a sério, a travel deal
  - "percurso"      # blocked: percurso de crescimento (buzzword) | allowed: um percurso a pé
  - "universo"      # blocked: o universo da marca | allowed: astronomia
  - "mergulho"      # blocked: um mergulho nos dados | allowed: o mergulho no mar
  - "promover"      # blocked: promover o engagement, promover uma cultura | allowed: promover um produto, o sono
  - "chave"         # blocked: um papel-chave, um fator-chave | allowed: uma chave a sério, a palavra-passe
  - "robusto"       # blocked: uma estratégia robusta | allowed: uma mala robusta, a sturdy product
```

---

## 11. SOFT DEDUCTIONS (-2 POINTS EACH)

Use sparingly or replace. Words resolved to a higher-priority category by precedence (Section 4) are left out.

```yaml
soft_deductions_minus_2:
  - "crucial"              # use "importante" or "necessário"
  - "essencial"            # use "importante" or "necessário"
  - "fundamental"          # use "importante" or "necessário"
  - "inovador"             # use "novo" or describe what is different
  - "ambicioso"            # state the goal
  - "verdadeiro"           # when an intensifier ("um verdadeiro prazer"). OK when it means genuine (INFERRED)
  - "único"                # when hype ("uma experiência única"). State what is different
  - "uma infinidade de"    # state the number
  - "estratégico"          # filler adjective. OK in genuine strategy contexts
  - "impactante"           # use "eficaz" or state the effect
  - "descobre"             # first use free, -2 from the second. Also "descubra"
  - "aprofundar"           # when filler. Use "ver" or "estudar"
  - "resta saber"          # AI hedging. Use "ainda não sabemos"
  - "vibrante"             # state what is lively and why
  - "dinâmico"             # when filler ("uma equipa dinâmica"). State what the team or place does
```

---

## 12. SOFT DEDUCTIONS (-1 POINT EACH)

Words overlapping with cut_always (Section 7.3) are left out, because the structural removal takes priority.

```yaml
soft_deductions_minus_1:
  hedging: ["acho que", "penso que", "talvez", "porventura", "poderá", "provavelmente", "possivelmente"]
  filler_words: ["sinceramente", "para ser sincero", "honestamente"]  # realmente, simplesmente, literalmente covered by cut_always (Section 7.3)
  unnecessary_transitions: ["além disso", "ademais", "no entanto", "contudo", "portanto", "por conseguinte"]  # max 2 per piece, penalty from the 3rd

  weak_adjectives: ["incrível", "fantástico", "maravilhoso", "espetacular", "excelente", "fabuloso", "giro"]
  weak_adjectives_contextual:
    - "enorme"         # use "grande", or state the specific scale
    - "poderoso"       # when filler, use "eficaz" or state the specific capability

  vague_verbs: ["fazer", "colocar", "realizar", "efetuar", "permitir"]  # replace with specific verbs

  ai_phrases: ["Boa pergunta!", "É um excelente ponto", "Terei todo o gosto em ajudar", "Obrigado por partilhares"]
  ai_phrases_contextual:
    - "imagina"        # as a setup phrase. State directly instead
    - "entusiasmado"   # AI enthusiasm, and a gendered ending

  buzzwords: ["impactar", "escalar", "alavancar", "quick win"]
  buzzwords_contextual:
    - "onboarding"     # OK once per piece in HR or SaaS context
    - "engagement"     # OK in a report for partners. In creator copy name the likes and comments
```

---

## 13. CONTEXT-DEPENDENT FLAGS

Not penalised automatically but checked for clarity and precision.

```yaml
context_flags:
  - "isto"      # check for a clear referent, replace with "este [noun]" if vague
  - "o mesmo"   # as a pronoun, replace with the noun
  - "o qual"    # stiff, use "que" or start a new sentence
  - "seu"       # your or his, her and their. Use "dele" or "dela", or name the owner
  - "coisas"    # replace with a specific noun, almost always too vague
  - "solução"   # overused in B2B, replace with plataforma, ferramenta, produto or serviço
```

---

## 14. ✅ PRE-PUBLISH CHECKLIST

Run through this checklist before finalising any Portuguese content.

```yaml
pre_publish_checklist:
  runtime:
    - "Two-pass self-audit loop completed (Section 3)"
    - "Phase 2 audit findings addressed in final output"
    - "No new AI patterns introduced during revision"

  punctuation_and_formatting:
    - "No travessões or en dashes as incises, no semicolons, no inline bold or italic emphasis"
    - "Spelling of the 1990 agreement in its Portugal form"
    - "Straight quotes or aspas « », never curly quotes, one style per piece"
    - "The pronoun after the verb with a hyphen in a plain main clause"
    - "At most one exclamation mark per piece"
    - "Amounts in the house format €150"
    - "No @, x or 'o/a' as a gender ending"
    - "Max 1 ellipsis per piece"
    - "Sentence case headings"
    - "Max 1 emoji per piece (must add clarity or tone, not decoration)"

  structure:
    - "No 'não só X, mas também Y' patterns or their variants"
    - "No excessive three-item enumerations (2+ triads per 300 words)"
    - "No setup language (Section 6.3)"
    - "No copula avoidance ('serve como', 'conta com'). Use 'é' or 'tem'"
    - "No synonym cycling (same entity, same word)"
    - "No false ranges, inline-header lists, generic conclusions or fragmented headers"
    - "No 'Conclusão' or 'Em conclusão' as a section header"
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
    - "'Isto' and 'o mesmo' point at a clear noun"

  voice:
    - "Active voice used throughout"
    - "Reader addressed in the register the reading system picked, the pronoun left out"
    - "No tu forms and third person forms mixed in one piece, and no você"
    - "Sentences vary in length"
    - "No hedging when certainty is possible"
    - "Claims backed by data or examples where possible"
    - "Writing has personality, not just correctness (Section 2.3)"
    - "Opinions and reactions present where appropriate"
    - "Complexity acknowledged, not flattened into neat categories"

  portuguese_specific:
    - "Verbs preferred over noun stacks"
    - "No literally translated English idioms or adapted English verbs (Section 7.8)"
    - "Platform nouns kept as they are (UGC, Reel, Story, TikTok)"
    - "No administrative register unless the context demands it"
    - "No customer-service phrases such as 'Não hesites em' (Section 9)"
    - "No supply-side framing ('Oferecemos'). Use benefit-first ('Recebes')"
    - "Portugal forms only: palavra-passe, guardar, equipa, a carregar (Section 7.9)"
```

---

## 15. QUALITY KPIs

Measurable targets for Portuguese content quality. Use these to evaluate content during the Phase 2 audit (Section 3).

```yaml
quality_kpis:
  anglicismo_rate:         { metric: "Percentage of idioms literally translated from English", target: "0%" }
  triad_density:           { metric: "Ratio of three-item lists per 100 words", target: "< 0.3" }
  active_voice_ratio:      { metric: "Percentage of sentences in active voice", target: ">= 90%" }
  impersonal_construction: { metric: "Passive or impersonal constructions ('foi', 'é necessário', 'deve-se') per 150 words", target: "<= 2" }
  register_consistency:    { metric: "Percentage of second-person forms in the register the reading system picked", target: "100%" }
  brazilian_forms:         { metric: "Words or grammar of Section 7.9 left in the text", target: "0" }
```

---

## 16. SHORT APP TEXT

Buttons, labels, titles, messages and push texts are too short for the two-pass audit. These rules replace it there.

```yaml
short_app_text:
  button:   { form: "infinitive for a command to the app, one or two words, no full stop", right: ["Guardar", "Carregar vídeo", "Ver ofertas"], note: "The infinitive works in both registers. A playful creator button may take the tu imperative: 'Mostra o teu vídeo'." }
  label:    { form: "noun without an article, no full stop", right: ["Data de entrega", "Ofertas ativas"], wrong: "A data da entrega" }
  title:    { form: "noun or short statement, no full stop, sentence case", right: "A primeira campanha" }
  message:  { form: "what happened, then what to do next", right: "Não foi possível guardar as alterações. Tente novamente.", informal: "Não conseguimos guardar as alterações. Tenta outra vez." }
  error:    { form: "'Não foi possível' and one way out", wrong: "Ops! Algo deu errado." }
  push:     { form: "the news in the first five words", right: "O teu vídeo é para amanhã" }
  empty:    { form: "'Sem' or 'Não há' and the noun", right: "Sem resultados", wrong: "Não foram encontrados resultados" }
```

- **Drop "por favor".** Portuguese interfaces do not need it. Keep it only where the app asks a real favour
- **Follow the punctuation of the source.** Never add a full stop to a button, a label or a title
- **Write running work with "a" and the infinitive:** "A carregar...", never "Carregando..."
- **Write for every reader.** Use a form without a gendered ending: "Damos-te as boas-vindas" for "Bem-vindo", and "Vamos a isso?" for "Estás pronto?". The neutral register writes "Damos-lhe as boas-vindas" and "Vamos começar?". "Tens a certeza?" fits every reader as it is
- **Keep numbers, percent signs and placeholders** exactly as the source has them
