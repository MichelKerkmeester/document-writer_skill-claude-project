---
title: "Rules - Human Voice - FR"
description: "French Human Voice hard blockers and structural rules every deliverable must pass."
trigger_phrases:
  - "french human voice rules"
  - "règles de voix humaine"
  - "mots interdits"
  - "détection des tics d'ia"
  - "pre-publish checklist"
importance_tier: critical
contextType: general
version: 0.110.0.0
---

# Rules - Human Voice - FR

The Human Voice Rules - FR (HVR-FR) set the writing standard for all AI-generated French content. They remove detectable AI patterns in French, hold the house punctuation and make every piece read as if a French-speaking professional wrote it. This document is the canonical, system-agnostic French ruleset for France and Belgium. Individual content systems inherit these rules and may extend them with system-specific overrides.

**Review status:** awaiting native review. No French-speaking reviewer has checked this card yet. The word lists and examples rest on research, and the entries marked INFERRED or UNVERIFIED are the ones to check first.

**Sources:** the hard-blocker words map the English list. French Wikipedia names punctuation and structure tells only, and the French word evidence comes from copywriting blogs, not corpus studies.

**Language:** This rules document is written in English. Blocker words, phrases and examples are in French.

---

## 1. OVERVIEW

### Purpose

Defines the global French Human Voice Rules: hard blockers, banned words and phrases, punctuation discipline, anglicism calques and AI-pattern detection that every French deliverable must pass. It is the canonical, system-agnostic French ruleset.

### When to Use

- Loading is decided by the system that reads this card, never by this card. Seven systems read this shared corpus through different routers, so any single loading rule stated here is wrong for some of them. Check the reading system's own routing contract.
- Checking French output against hard blockers, banned words and soft deductions
- Applying the rule-precedence model and the pre-publish checklist

---

## 2. VOICE DIRECTIVES

These directives define the target voice for French content. They set what to aim for before the remaining sections define what to avoid.

### 2.1 Voice principles

```yaml
voice_directives:
  active_voice:
    directive: "Use active voice. Put the subject before the verb. French AI output leans on passive and impersonal constructions. Resist them."
    example: { wrong: "La réunion a été annulée par la direction.", right: "La direction a annulé la réunion." }
    french_trap: "Watch for 'il est', 'il convient de', 'a été', 'est réalisé par' and a run of 'on'. These are passive and impersonal tells in French."

  direct_address:
    directive: "Address the reader directly with 'tu', 'ton', 'ta', 'tes' and 'toi'. Keep that register from the first line to the last."
    example: { wrong: "Les créateurs remarqueront que la plateforme fait gagner du temps.", right: "Tu gagnes du temps avec la plateforme." }
    register_note: "House register is tu, as Dutch deals use je and German deals use du. The partner app is the one exception and uses vous, see `Voice - Partner App - FR`. Imperatives take the tu form: Reçois, Partage, Découvre, Teste. Never mix tu and vous in one piece, and keep verb endings and possessives on the same register."

  conciseness:
    directive: "Be direct. Cut fluff. Say it in fewer words."
    example: { wrong: "Il est important de noter que la date limite tombe vendredi.", right: "La date limite est vendredi." }

  simple_language:
    directive: "Use common words. If a simpler French word exists, use it. Avoid administrative French and Latinate abstractions."
    example: { wrong: "Nous procédons à la mise en place d'une optimisation de nos processus.", right: "Nous améliorons notre façon de travailler." }

  verbs_over_nouns:
    directive: "Prefer a verb to a stack of nouns. French AI output overuses nouns, possessive determiners and numbers compared with human writing."
    example: { wrong: "La réalisation de la publication de ta vidéo", right: "Publie ta vidéo" }

  clarity:
    directive: "Focus on clarity. One idea per sentence when possible."

  conversational_tone:
    directive: "Write naturally. Read it aloud. If it sounds stiff or formal, rewrite it."

  benefit_first:
    directive: "Write from the reader's side. State what the creator gets, not what the company provides."
    example: { wrong: "Nous proposons une large gamme de soins.", right: "Tu reçois trois soins visage à tester chez toi." }
    ban: "Never frame with 'Nous proposons' or 'Nous offrons'. Use 'Tu reçois' or 'Tu profites de' instead."

  authenticity:
    directive: "Be honest. If something has problems, say so. No promotional tone. If a claim sounds like a film trailer, rewrite it to sound like a friend's recommendation."
    example: { wrong: "Notre solution révolutionnaire transforme chaque aspect de ta routine.", right: "Le sérum remplace deux étapes de ta routine du soir." }
    modesty_filter: "French readers distrust hype. Aim for understatement. Replace 'Ce soin va sublimer ta peau' with 'Ce soin hydrate ta peau'."

  practical_focus:
    directive: "Focus on practical, actionable information. Back claims with data or examples."

  sentence_rhythm:
    directive: "Vary sentence lengths to create rhythm."
    guidance:
      - "Mix short sentences (under 8 words) with medium (8-15) and long (15-25)"
      - "Use a short sentence after a complex idea for impact"
      - "French relative clauses (qui, que, dont) chain into long sentences. Break them up."
```

### 2.2 Certainty principle

```yaml
certainty_principle:
  directive: "Prefer certainty when facts support it"
  rationale: "Hedging weakens claims. When you know something is true, state it directly."
  examples:
    - { hedging: "Cette méthode pourrait améliorer les résultats.", direct: "Cette méthode améliore les résultats." }
    - { hedging: "Tu gagneras peut-être du temps.", direct: "Tu gagnes en moyenne deux heures par semaine." }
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
    example: { flat: "Les résultats étaient mitigés.", voiced: "Les résultats m'ont surpris. La moitié a progressé, le reste a reculé." }

  acknowledge_complexity:
    directive: "Express mixed feelings. Real people don't sort everything into neat categories."

  controlled_imperfection:
    directive: "Perfect structure feels algorithmic. Allow occasional asides and sentence fragments when they add authenticity."
    note: "Does not override conciseness or clarity. Means choosing natural flow over mechanical symmetry."

  emotional_specificity:
    directive: "Name specific feelings and images, not abstract labels."
    example: { abstract: "Les résultats étaient décevants.", specific: "On visait 10 % de croissance. On a fait 2 %. C'est une déception." }

  use_first_person:
    directive: "Use 'je' when appropriate. First person is honest, not unprofessional."
    note: "Not appropriate for all content types. Avoid in formal reports, legal content and compliance documentation."
```

---

## 3. HVR RUNTIME MODEL

All French content generation, editing and review tasks follow the two-pass self-audit loop. A single pass is not enough, because first-pass rewrites often bring in new AI patterns while fixing old ones.

### 3.1 Two-pass self-audit loop

```yaml
hvr_runtime:
  execution_model: "two-pass-self-audit"

  phase_1_draft:
    description: "Generate or rewrite French content applying all HVR-FR rules (Sections 2-13)"
    apply: [voice_directives, punctuation_standards, structural_pattern_checks, content_pattern_detection, hard_blocker_checks, context_dependent_checks, soft_deduction_checks, context_flag_checks]
    output: draft_text

  phase_2_audit:
    description: "Audit the draft for AI patterns that survived the first pass"
    prompt: "Relis le texte comme un lecteur français sceptique. Qu'est-ce qui sonne encore comme une IA ?"
    focus_areas:
      - "Residual French blocker words or phrases"
      - "Structural patterns (triads, 'non seulement X, mais aussi Y', setup language, copula avoidance, synonym cycling)"
      - "Tonal flatness, excessive hedging or robotic cadence"
      - "Sentence rhythm monotony and generic claims"
      - "Significance inflation and generic positive conclusions"
      - "Formatting tells (emoji, title case, curly quotes or apostrophes, inline-header lists)"
      - "Voiceless writing that is technically clean but lacks personality (Section 2.3)"
      - "Passive and impersonal constructions ('il est', 'il convient de', 'a été')"
      - "Noun stacks where a verb would do"
      - "tu and vous mixed within the piece"
      - "English idioms translated word for word (Section 7.8)"
      - "Supply-side framing ('Nous proposons') instead of benefit-first ('Tu reçois')"
      - "Belgian meal words in a Belgian Local deal (Section 7.9)"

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

- **plongée (deep dive)**: context_dependent (Section 10) for the noun. The verb "plonger dans" is a hard blocker word (Section 8), and "Plongeons dans" is a phrase blocker (Section 9).
- **paysage (landscape)**: context_dependent (Section 10) for the word. "Dans le paysage numérique actuel" stays a phrase blocker (Section 9).
- **favoriser (foster)**: context_dependent (Section 10). Plain French uses it literally, as in "favoriser la digestion", so it is not a hard blocker.
- **au cœur de (at the heart of)**: banned metaphor only (Section 7.1).
- **découvre, découvrez (discover)**: soft deduction only (Section 11), from the second use. It is also a plain call-to-action verb.
- **vraiment, très, simplement, clairement**: cut_always only (Section 7.3). Structural removal supersedes scoring.

---

## 5. PUNCTUATION & FORMATTING STANDARDS

All AI-generated French content follows these punctuation rules without exception. Where native French typography differs, the house rule below wins.

```yaml
formatting_rules:
  em_dash:         { action: "NEVER use the em dash (—) or the en dash (–) as an incise", replace_with: "comma, full stop or parentheses", reason: "French Wikipedia's AI-detection page names the cadratin as an AI tell" }
  semicolon:       { action: "NEVER use (;)", replace_with: "two sentences or a conjunction", note: "Normal in French print. Two sentences read as natural French." }
  apostrophe:      { action: "Straight apostrophe (') only. Never the curly apostrophe (U+2019).", reason: "French Wikipedia flags curly or mixed apostrophes as an AI tell" }
  quotation_marks: { action: "Straight quotes (\") or French guillemets « » with a plain space inside. Pick one style per piece. Never curly quotes (U+201C, U+201D)." }
  space_before_marks: { action: "In prose, put a narrow no-break space (U+202F) before ! and ?, as in 'Tu veux tester ?'. Labels stay 'Label:' with no space before the colon. This covers every French line of the reply as well as the deal, the closing change question included.", note: "Where a renderer drops U+202F, use the no-break space (U+00A0) instead. Never a plain space (U+0020), which lets the mark wrap to the start of the next line on a narrow phone screen. INFERRED, pending native review and a render check in the app." }
  prose_colon:     { action: "Avoid the colon in French prose. Write a full stop instead.", note: "France and Belgium put a space before the colon and Québec does too, so a tight colon in prose matches no French convention. Labels keep 'Label:' as the house shape." }
  inline_emphasis: { action: "NEVER use bold or italic for emphasis in output. Use sentence structure to create impact. OK for structural Markdown (headers, links)." }
  ellipsis:        { action: "Max 1 per piece, written as three dots (...). Trailing thought only. No dramatic pauses." }
  heading_case:    { action: "Sentence case only. This is the native French convention, and extra capitals are an AI tell." }
  emoji:           { action: "Max 1 per piece. Must add clarity or tone, not decoration." }
  point_median:    { action: "NEVER use the point médian (·) or other inclusive-writing dots", example: { banned: "créateur·rice·s" }, note: "France (2017 circular) and Wallonia-Brussels both advise against it. Whether to write 'créateurs' or 'créateurs et créatrices' is an open team decision." }
  euro_amounts:    { action: "House format €150, symbol first with no space. Never 150 €.", detail: "Decimal comma (€27,95). Write thousands with a plain space (€1 500) or avoid them." }
  oxford_comma:    { action: "Not applicable in French. French puts no comma before 'et' or 'ou' in a list." }
```

---

## 6. AI STRUCTURAL PATTERNS TO AVOID

### 6.1 "Non seulement X, mais aussi Y" ban

Never use this construction or any variant.

```yaml
non_seulement_x_mais_aussi_y:
  action: "NEVER use"
  banned_variants:
    - "Non seulement X, mais aussi Y"
    - "Non seulement X, mais Y"
    - "Pas seulement X, mais Y"
    - "Ce n'est pas X, c'est Y"
    - "Il ne s'agit pas seulement de X, il s'agit de Y"
    - "Plus qu'un simple X"
    - "Bien plus que X"
  replacements: ["State X. State Y as a separate sentence.", "Use 'et' to combine.", "Lead with the stronger point."]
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
banned_setup_phrases: ["En conclusion", "En résumé", "En somme", "Il convient de noter", "Il est important de noter", "Explorons", "Plongeons dans", "Jetons un œil à", "Lorsqu'il s'agit de", "Dans le monde de", "À l'ère de", "Au bout du compte", "Sans plus attendre", "Comme nous le savons tous", "Il va sans dire", "Tout d'abord", "Avant toute chose", "Enfin et surtout", "Dans cette optique", "À cet égard", "Cela étant dit", "Comme nous l'avons vu", "Premièrement... deuxièmement... enfin"]
```

### 6.4 Copula avoidance ban

When "est" or "a" works, use it. Don't swap in an elaborate construction.

```yaml
copula_avoidance:
  banned_substitutes:
    - "sert de"              # use "est"
    - "fait office de"       # use "est"
    - "se pose en"           # use "est"
    - "se distingue par"     # use "a" or "est"
    - "dispose de"           # use "a" (when describing attributes)
    - "joue un rôle clé dans" # state what it does
    - "propose"              # use "a" (when describing attributes)
    - "offre"                # use "a" or "donne" (when describing attributes)
  note: "Acceptable when they add real meaning (e.g. 'Le pare-feu sert de barrière')."
```

### 6.5 Synonym cycling

When referring to the same thing, use the same word. AI models cycle through synonyms because of repetition penalties. Signal: 3+ different words for the same entity in one piece. Natural variation (a name and "il" or "elle") is acceptable.

### 6.6 False ranges

Remove "de X à Y" constructions where the endpoints share no meaningful scale. Genuine ranges are acceptable (e.g. "des températures de -10 °C à 40 °C").

### 6.7 Inline-header vertical lists

Restructure bolded-header bullet lists (bold plus colon) into prose or simpler lists. Acceptable for glossaries, API docs and config guides.

### 6.8 Generic positive conclusions and the conclusion trap

End with specifics, not sentiments. Banned phrases: "L'avenir s'annonce prometteur", "Des temps passionnants nous attendent", "C'est une avancée majeure", "Les possibilités sont infinies", "Nous avons hâte de voir la suite", "Ce n'est que le début", "Le meilleur reste à venir", "poursuivre leur quête d'excellence".

```yaml
conclusion_trap:
  banned_headers: ["Conclusion", "En conclusion", "Pour conclure"]
  note: "Banned as section headers or sentence openers. French Wikipedia lists a closing Conclusion section as an AI tell."
  short_content_rule: "If content is under 400 words, a concluding paragraph is prohibited unless it introduces a new, specific call to action."
```

### 6.9 Fragmented headers and question headings

Remove generic sentences that restate the heading. Jump straight to substance. Don't phrase headings as questions ("Pourquoi choisir ce soin ?") unless the content is a real FAQ.

### 6.10 Passive and impersonal constructions

French AI output uses more passive and impersonal forms than human French writers. Flag and rewrite them.

```yaml
passive_voice_check:
  action: "Flag when more than 2 passive or impersonal constructions per 150 words"
  common_french_tells: ["a été", "ont été", "est réalisé par", "il est", "il convient de", "il s'agit de", "on peut", "il est possible de"]
  replacement_strategy: "Identify the actor and make them the subject. 'La vidéo a été publiée par le créateur' becomes 'Le créateur a publié la vidéo'."
```

---

## 7. CONTENT PATTERN DETECTION

### 7.1 Banned metaphors and clichés

```yaml
banned_metaphors:
  - "jeter un pont"                   -> "relier"
  - "la partie émergée de l'iceberg"  -> "un exemple"
  - "ouvrir la voie"                  -> "rendre possible"
  - "un monde où"                     -> remove or rephrase directly
  - "le paysage de"                   -> remove or use the specific noun
  - "au cœur de"                      -> "central dans" or state directly
  - "une arme à double tranchant"     -> "un compromis" or "a des inconvénients"
  - "changer la donne"                -> state the specific change
  - "faire bouger les lignes"         -> state the specific result
  - "sortir des sentiers battus"      -> remove entirely
  - "placer la barre plus haut"       -> "améliorer"
  - "élever le niveau"                -> "améliorer" or state what improves
  - "uniformiser les règles du jeu"   -> state the change
  - "une tempête parfaite"            -> state the specific factors
  - "l'éléphant dans la pièce"        -> state the issue directly
  - "matière à réflexion"             -> remove entirely
  - "une bouffée d'air frais"         -> state what is different or better
  - "la lumière au bout du tunnel"    -> state the specific positive outcome
  - "un savant mélange"               -> name what is mixed (INFERRED)
  - "un havre de paix"                -> state what makes the place quiet (INFERRED)
  - "un écrin"                        -> name the setting (INFERRED)
  - "une pépite"                      -> name the place or product (INFERRED)
  - "une explosion de saveurs"        -> name the flavours (INFERRED)
```

### 7.2 Generalisation fixes

Replace vague generalisations with specific, verifiable claims:

- "Beaucoup d'entreprises" -> name the company or the number
- "Des études montrent" -> name the study and year
- "Les experts s'accordent" -> name the expert
- "Ces dernières années" -> state the year or timeframe
- "Un nombre croissant de" -> state the number or percentage
- "Selon la recherche" -> name the research, institution and year
- "Les leaders du marché" -> name the companies or people
- "Dans tous les secteurs" -> name the sectors
- "À maintes reprises" -> state when and how often
- "Certaines personnes" -> state who, or give a number

### 7.3 Unnecessary modifiers

Cut these words. They add no meaning. This is a structural removal, not a scored penalty (see Section 4.2).

```yaml
unnecessary_modifiers:
  cut_always: [vraiment, très, extrêmement, particulièrement, absolument, "tout à fait", littéralement, simplement, clairement, certainement, "bien sûr", "en effet", effectivement, réellement, totalement, incroyablement, "assez (before an adjective only, never in 'assez de')", "plutôt (before an adjective only, never in 'plutôt que')"]
  note: "If any of these also appear in a scored section, the structural removal takes priority (Section 4.2)."
```

### 7.4 Output warnings

```yaml
output_warnings:
  - "Do not include meta-commentary about the writing process in output."
  - "Do not add disclaimers or notes about tone choices."
  - "Do not reference these rules in output."
  - "Do not explain why a word was avoided or replaced."
  - "Do not include lines such as 'J'ai gardé ce texte concis' or 'J'ai évité le jargon'."
  - "Do not include knowledge-cutoff disclaimers or date-hedging phrases ('à ma connaissance', 'd'après les informations disponibles', 'bien que les détails soient limités')."
  - "Do not include training-data hedging ('Selon ma dernière mise à jour', 'Je n'ai pas accès aux données en temps réel')."
```

### 7.5 Significance inflation

State what happened without editorialising its importance. If something is a turning point, give the evidence rather than declaring it.

```yaml
significance_inflation_banned: ["marque un tournant dans", "pose les bases de", "une empreinte indélébile", "témoigne de", "souligne l'importance de", "reflète les grandes tendances de", "représente un changement dans", "un tournant majeur", "façonner l'avenir de", "profondément ancré dans", "s'inscrit dans", "contribue à"]
```

### 7.6 Notability and media emphasis

Don't claim notability by listing media outlets or follower counts. Cite specific coverage with specific claims. Banned: listing 3+ outlets without a claim, "une forte présence sur les réseaux sociaux avec plus de X abonnés", "a été présenté dans", "relayé par les grands médias".

### 7.7 Formulaic challenges sections

Replace formulaic "malgré les défis, continue de prospérer" structures with specific facts. Banned: "Malgré sa [qualité], [sujet] fait face aux défis typiques de", "Malgré ces défis, [sujet] continue de prospérer", "Défis et héritage", "Perspectives d'avenir", "fait face à plusieurs défis, notamment".

### 7.8 Anglicismes (literal English calques)

French AI output often translates English idioms and verbs word for word. These calques read as foreign in natural French and are clear AI tells.

```yaml
anglicismes:
  directive: "If an idiom doesn't exist in natural French, don't translate it. Rephrase the meaning."
  banned_calques:
    - "faire du sens"                 -> "avoir du sens"
    - "être sur la même page"         -> "être d'accord"
    - "penser en dehors de la boîte"  -> remove or "penser autrement"
    - "passer au niveau supérieur"    -> state what improves
    - "faire la différence" (for make a difference) -> name the specific impact
    - "adresser un problème"          -> "traiter un problème"
    - "définitivement" (for definitely) -> "sans aucun doute" or cut
    - "une opportunité" (for a chance) -> "une occasion"
    - "supporter" (for support)       -> "soutenir"
    - "au jour d'aujourd'hui"         -> "aujourd'hui" (a redundancy, not an anglicism)
    - "une audience" (for a creator's followers) -> "ta communauté" or "tes abonnés" (INFERRED)
  brand_article: "English drops the article before a brand name, French keeps it when the name opens on a common noun such as Savonnerie, Chocolaterie or Brasserie. Write 'de la Savonnerie des Alpilles' and 'à la Brasserie Mélusine'. A coined name with no common noun, such as Mateas, takes no article. INFERRED."
  adapted_verbs: "Avoid English verbs given French endings, such as 'scaler', 'shortlister' and 'checker'. Use the French verb."
  allowed_loanwords: [UGC, Reel, Story, TikTok, feed, hashtag, "Spark Ad", "Partnership Ad"]
  note: "Creator platform nouns are normal in French creator copy and stay as they are. This rule targets translated idioms and adapted verbs, not established loanwords."
```

### 7.9 Français de Belgique

One card covers France and Belgium. Typography, register and the blocker lists are shared. These notes cover the differences that can change a deal.

```yaml
belgian_french:
  meal_words:
    rule: "In Belgium, déjeuner is breakfast, dîner is lunch and souper is the evening meal. In France, dîner is the evening meal. 'Un dîner pour deux' means a different meal on each side of the border."
    guidance: "In a Belgian Local restaurant deal, name the time ('le midi', 'le soir') so the meal reads the same in both markets."
    status: "UNVERIFIED. Research relays the BDLP Belgique entries for all three words. Re-check bdlp.org in a browser before any system encodes it."
  phone:
    rule: "Belgian French says GSM where France says portable."
    status: "UNVERIFIED. Research relays the BDLP Belgique entry. Re-check bdlp.org in a browser."
  praline:
    rule: "In Belgium a praline is a filled chocolate. In France it is a caramelised almond."
    guidance: "In a deal shown to creators in France, write 'chocolats fourrés (pralines)'."
    status: "UNVERIFIED. Research relays the BDLP Belgique entry."
  courses:
    rule: "In Belgium and Switzerland 'les services' can name the courses of a meal. In France it reads as the service in the dining room."
    guidance: "Name the courses, as in 'entrée, plat et dessert', so the menu reads the same in both markets."
    status: "INFERRED. Not checked against BDLP."
  endeans:
    rule: "Belgian French writes endéans for 'dans les' before a deadline."
    guidance: "Write 'dans les 14 jours' in Requirements, even when a Belgian brief says endéans."
    status: "UNVERIFIED. Research relays the BDLP Belgique entry."
  numbers:
    rule: "Belgium writes septante and nonante where France writes soixante-dix and quatre-vingt-dix."
    note: "Deal copy writes amounts as digits, so this rarely surfaces."
  place_names:
    rule: "Follow the reading system's address rule. Whether a French deal writes Anvers or Antwerpen is an open team decision."
```

---

## 8. HARD BLOCKER WORDS

plonger dans, dévoiler, révolutionner, révolutionnaire, de pointe, à la pointe, en constante évolution, mettre en lumière, faire la lumière sur, tirer parti de, résonner, autonomiser, disrupter, curaté, sublimer, holistique, synergie, paradigme, incontournable, remarquable, tapisserie, fascinant, captivant, niché

Blocked as metaphor, allowed when literal: naviguer, paysage, débloquer, écosystème, voyage, parcours, univers, plongée, embarquer, robuste (Section 10).

Each of these words triggers AUTOMATIC FAILURE in French content at -5 points per occurrence. Replacements:

```yaml
hard_blockers:
  # Core French AI tells, mapped from the EN Core list
  core:
    - plonger dans            # use "regarder de près" or "étudier"
    - dévoiler                # use "présenter" or "montrer"
    - révolutionner           # use "changer" or "renouveler"
    - révolutionnaire         # use "nouveau" or state what is different
    - de pointe               # use "moderne" or "récent"
    - à la pointe             # use "moderne" or state the specific feature
    - en constante évolution  # use "qui change" or remove
    - mettre en lumière       # use "montrer" or "expliquer"
    - faire la lumière sur    # use "expliquer"
    - tirer parti de          # use "utiliser"
    - résonner                # use "parler à" or "toucher"
    - autonomiser             # use "permettre à" or state the specific ability
    - disrupter               # use "changer" or state the specific change
    - curaté                  # use "sélectionné" or "choisi"
    - holistique              # use "complet" or "global"
    - synergie                # state what works together
    - paradigme               # use "modèle" or "approche"
    - remarquable             # state the specific quality
    - tapisserie              # use "mélange" (when metaphorical tapestry)

  # French marketing tells
  extended:
    - sublimer                # use "mettre en valeur" or state the effect (INFERRED)
    - incontournable          # state why it matters
    - fascinant               # state what holds attention
    - captivant               # state what holds attention
    - niché                   # give the location ("dans une rue calme de")
```

---

## 9. HARD BLOCKER PHRASES

"Il est important de", "Il convient de", "Il est essentiel de comprendre", "Force est de constater", "Il va sans dire", "Au bout du compte", "Dans le monde d'aujourd'hui", "Dans le paysage numérique actuel", "À l'ère du numérique", "Lorsqu'il s'agit de", "Quand il s'agit de", "Plongez dans", "Plongeons dans", "Plonge dans", "Cela étant dit", "Soyons clairs", "La réalité, c'est que", "Dans un monde où", "Tu n'es pas seul", "La vraie question est", "Voici ce qu'il faut savoir", "Ce que la plupart des gens ignorent", "La vérité, c'est que", "Comme nous l'avons vu", "N'hésite pas à", "N'hésitez pas à", "J'espère que ce message te trouve bien", "Nous proposons", "Nous offrons", "Adapté à tes besoins"

Each of these phrases triggers AUTOMATIC FAILURE in French content at -5 points per occurrence. A phrase fails in either register and with any ending. The customer-service lines, the email opener and the supply-side lines are INFERRED from the Dutch and German cards and await native review.

---

## 10. CONTEXT-DEPENDENT BLOCKERS

Words blocked in most contexts but acceptable in specific technical or literal usage. When literal usage is confirmed, no penalty applies (see Section 4.1).

```yaml
context_dependent:  # -5 when metaphorical, 0 when literal
  - "naviguer"      # blocked: naviguer les défis, naviguer le marché | allowed: site web, GPS, interface d'app
  - "paysage"       # blocked: paysage marketing, paysage concurrentiel | allowed: photographie, géographie
  - "débloquer"     # blocked: débloquer ton potentiel, débloquer la croissance | allowed: téléphone, compte, niveau de jeu
  - "écosystème"    # blocked: écosystème de startups, écosystème de partenaires | allowed: biologie, écologie
  - "voyage"        # blocked: voyage client, voyage sensoriel | allowed: un vrai voyage, a travel deal
  - "parcours"      # blocked: parcours client (buzzword) | allowed: un parcours de randonnée, de golf
  - "univers"       # blocked: l'univers de la marque, plonge dans notre univers | allowed: astronomy
  - "plongée"       # blocked: une plongée dans les chiffres | allowed: la plongée sous-marine
  - "favoriser"     # blocked: favoriser l'engagement, favoriser une culture | allowed: favoriser la digestion, le sommeil
  - "clé"           # blocked: un rôle clé, un facteur clé | allowed: a literal key, une clé USB
  - "exploser"      # blocked: tes ventes vont exploser | allowed: literal
  - "embarquer"     # blocked: embarque pour un voyage sensoriel | allowed: embarquer à bord, a boat trip or flight deal
  - "robuste"       # blocked: une stratégie robuste | allowed: un bagage robuste, a sturdy product
```

---

## 11. SOFT DEDUCTIONS (-2 POINTS EACH)

Use sparingly or replace. Words resolved to a higher-priority category by precedence (Section 4) are left out.

```yaml
soft_deductions_minus_2:
  - "crucial"              # use "important" or "nécessaire"
  - "essentiel"            # use "important" or "nécessaire"
  - "innovant"             # use "nouveau" or describe what is different
  - "ambitieux"            # state the goal
  - "véritable"            # when an intensifier ("un véritable plaisir"). OK when it means genuine (INFERRED)
  - "unique en son genre"  # state what is different
  - "une multitude de"     # state the number
  - "stratégique"          # filler adjective. OK in genuine strategy contexts
  - "impactant"            # use "efficace" or state the effect
  - "découvre"             # first use free, -2 from the second. Also "découvrez"
  - "reste à voir"         # AI hedging. Use "on ne le sait pas encore"
  - "un aperçu de"         # use "un résumé de" or state the content
  - "primordial"           # use "important" or "nécessaire"
  - "vibrant"              # state what is lively and why
  - "dynamique"            # when filler ("une équipe dynamique"). State what the team or place does
```

---

## 12. SOFT DEDUCTIONS (-1 POINT EACH)

Words overlapping with cut_always (Section 7.3) are left out, because the structural removal takes priority.

```yaml
soft_deductions_minus_1:
  hedging: ["je pense", "je crois", "peut-être", "éventuellement", "pourrait", "probablement", "sans doute"]
  filler_words: ["honnêtement", "pour être honnête", "à vrai dire"]  # vraiment, simplement, littéralement covered by cut_always (Section 7.3)
  unnecessary_transitions: ["en outre", "par ailleurs", "néanmoins", "de plus", "dès lors", "en définitive"]  # max 2 per piece, penalty from the 3rd

  weak_adjectives: ["super", "génial", "top", "incroyable", "magnifique", "fantastique", "merveilleux", "sympa"]
  weak_adjectives_contextual:
    - "énorme"         # use "grand" or "beaucoup", or state the specific scale
    - "puissant"       # when filler, use "efficace" or state the specific capability

  vague_verbs: ["faire", "mettre", "avoir", "prendre", "permettre de"]  # replace with specific verbs

  ai_phrases: ["Bonne question !", "C'est un excellent point", "Je serais ravi de t'aider", "Merci de partager"]
  ai_phrases_contextual:
    - "imagine"        # as a setup phrase. State directly instead
    - "ravi"           # AI enthusiasm. State the specific reason for interest

  buzzwords: ["booster", "impacter", "challenger", "quick win"]
  buzzwords_contextual:
    - "onboarding"     # OK once per piece in HR or SaaS context
    - "bande passante" # metaphorical only. OK in networking context
```

---

## 13. CONTEXT-DEPENDENT FLAGS

Not penalised automatically but checked for clarity and precision.

```yaml
context_flags:
  - "il"        # check for a clear antecedent, replace with a specific noun if ambiguous
  - "ce"        # check for a clear referent, replace with "ce [nom]" if vague
  - "cela"      # check for a clear referent, replace with the specific noun if vague
  - "ça"        # check for a clear referent, OK in casual copy when the referent is clear
  - "choses"    # replace with a specific noun, almost always too vague
  - "trucs"     # replace with a specific noun, OK only in casual content
  - "solution"  # overused in B2B, replace with plateforme, outil, produit or service
```

---

## 14. ✅ PRE-PUBLISH CHECKLIST

Run through this checklist before finalising any French content.

```yaml
pre_publish_checklist:
  runtime:
    - "Two-pass self-audit loop completed (Section 3)"
    - "Phase 2 audit findings addressed in final output"
    - "No new AI patterns introduced during revision"

  punctuation_and_formatting:
    - "No em dashes or en dashes as incises, no semicolons, no inline bold or italic emphasis"
    - "Straight apostrophe only, never curly"
    - "Straight quotes or guillemets « », never curly quotes, one style per piece"
    - "A narrow no-break space (U+202F) before ! and ? in prose, or U+00A0 where U+202F is dropped, never a plain space"
    - "Labels written Label: with no space, and no colon in prose"
    - "Amounts in the house format €150"
    - "No point médian"
    - "Max 1 ellipsis per piece"
    - "Sentence case headings"
    - "Max 1 emoji per piece (must add clarity or tone, not decoration)"

  structure:
    - "No 'non seulement X, mais aussi Y' patterns or their variants"
    - "No excessive three-item enumerations (2+ triads per 300 words)"
    - "No setup language (Section 6.3)"
    - "No copula avoidance ('sert de', 'fait office de'). Use 'est'"
    - "No synonym cycling (same entity, same word)"
    - "No false ranges, inline-header lists, generic conclusions or fragmented headers"
    - "No 'Conclusion' or 'En conclusion' as a section header"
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
    - "'Ce' and 'cela' point at a clear noun"

  voice:
    - "Active voice used throughout"
    - "Reader addressed with tu, ton, ta, tes"
    - "No tu and vous mixed in one piece"
    - "Sentences vary in length"
    - "No hedging when certainty is possible"
    - "Claims backed by data or examples where possible"
    - "Writing has personality, not just correctness (Section 2.3)"
    - "Opinions and reactions present where appropriate"
    - "Complexity acknowledged, not flattened into neat categories"

  french_specific:
    - "Verbs preferred over noun stacks"
    - "No literally translated English idioms or adapted English verbs (Section 7.8)"
    - "Platform nouns kept as they are (UGC, Reel, Story, TikTok)"
    - "No administrative register unless the context demands it"
    - "No customer-service phrases such as 'N'hésite pas à' (Section 9)"
    - "No supply-side framing ('Nous proposons'). Use benefit-first ('Tu reçois')"
    - "Belgian Local deal: meal named by time of day, not by dîner or souper (Section 7.9)"
```

---

## 15. QUALITY KPIs

Measurable targets for French content quality. Use these to evaluate content during the Phase 2 audit (Section 3).

```yaml
quality_kpis:
  anglicisme_rate:        { metric: "Percentage of idioms literally translated from English", target: "0%" }
  triad_density:          { metric: "Ratio of three-item lists per 100 words", target: "< 0.3" }
  active_voice_ratio:     { metric: "Percentage of sentences in active voice", target: ">= 90%" }
  impersonal_construction: { metric: "Passive or impersonal constructions ('il est', 'il convient de', 'a été') per 150 words", target: "<= 2" }
  register_consistency:   { metric: "Percentage of second-person forms in the tu register", target: "100%" }
```

---

## 16. SHORT APP TEXT

Buttons, labels, titles, messages and push texts are too short for the two-pass audit. These rules replace it there.

```yaml
short_app_text:
  button:   { form: "infinitive, one or two words, no full stop", right: ["Enregistrer", "Ajouter une vidéo", "Voir les offres"], note: "The infinitive fits tu and vous alike. A playful creator button may take the tu imperative: 'Montre ta vidéo'." }
  label:    { form: "noun without an article, no full stop", right: ["Date de livraison", "Offres en ligne"], wrong: "La date de la livraison" }
  title:    { form: "noun or short statement, no full stop, sentence case", right: "Votre première campagne" }
  message:  { form: "what happened, then what to do next", right: "L'enregistrement a échoué. Réessayez.", informal: "Ça n'a pas marché. Réessaie." }
  error:    { form: "what did not work and one way out", wrong: "Oups ! Une erreur est survenue." }
  push:     { form: "the news in the first five words", right: "Ta vidéo est pour demain" }
  empty:    { form: "'Aucun' or 'Aucune' and the noun", right: "Aucun résultat", wrong: "Aucun résultat n'a été trouvé" }
```

- **Drop "veuillez" where the imperative is enough.** "Réessayez" says the same as "Veuillez réessayer" in half the space
- **The space before ? and ! costs a character.** It is the no-break space of Section 5, never a plain one
- **A column header fits in 10 visible characters.** "Brouillons" and "Terminées" fit
- **Write for every reader.** Use a form without a gendered ending: "Bienvenue" fits everyone, "On y va ?" replaces "Prêt ?" and "Confirmer la suppression ?" replaces "Es-tu sûr ?"
- **Follow the punctuation of the source.** Never add a full stop to a button, a label or a title
- **Keep numbers, percent signs and placeholders** exactly as the source has them
