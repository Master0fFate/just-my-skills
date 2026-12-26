# Human editing and meaning preservation

Use for humanizing prose, documentation, PR descriptions, articles, or substantial product copy. Edit as connected writing rather than word-swapping from a ban list.

Preserve facts, names, numbers, dates, quotations, citations, rankings, uncertainty, and material claims. Never invent anecdotes, credentials, reactions, or attribution; if evidence is missing, retain the uncertainty or flag the gap instead of cutting a real claim as filler.

Match a supplied sample's formality, rhythm, vocabulary, punctuation, and deliberate quirks. Keep specificity, mixed feelings, humor, useful asides, and varied sentence lengths. Technical and reference text stays neutral; ordinary formal writing is not AI slop.

## Patterns to inspect

- Inflated importance, legacy claims, name-dropping, sales adjectives, and vague attribution that add no supported information.
- Shallow analysis appended as participial phrases; fake ranges; generic challenges-and-future sections; decorative headings or repeated summaries.
- Stock AI vocabulary, avoidance of simple verbs such as is/has, synonym cycling, forced rule-of-three lists, and repeated negative-parallel formulas.
- Mechanical transitions, overused dashes, bold mini-headings, emojis, typographic changes, or lists that erase the writer's natural structure.
- Chatbot greetings and sign-offs, excessive agreement, knowledge-cutoff disclaimers, and plausible guesses about missing facts.
- Filler phrases, stacked qualifiers, generic optimistic endings, needless hyphenated phrases, and passive constructions that hide the actor.
- Declarations of a deeper truth, announcements of the next point, headings restated in the first sentence, forced punchlines, and formulaic sayings.
- Fake-candid hooks, unsupported defenses against unnamed objections, and implausible alternatives introduced only to reject them.
- Documentation about the previous draft when the document should describe current behavior. Keep history in release notes and migration guides when it serves their purpose.

Treat these as contextual signals, not automatic bans. Keep quoted text, proper names, real alternatives, scope limits, legal notices, deliberate repetition, and the writer's own punctuation; a single phrase, clean grammar, or an em dash does not prove AI authorship.

## Pass and delivery

Read the source, draft a coherent rewrite, review rhythm and voice, then compare source and result for added or missing claims. Rewrite an awkward paragraph around its actual point instead of stacking phrase-level patches. Return the final rewrite by default; provide diagnosis or before/after material when requested.

For file edits, change the prose in place while preserving code blocks, YAML, structured data, literal identifiers, and link targets unless their modification is part of the task. For embedded PR or product-copy work, deliver only the requested text, without editing-process commentary inside it.

Adapted from Humanizer by Siqi Chen and its use of [Wikipedia's Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). The original MIT notice is retained in [LICENSE-humanizer](../LICENSE-humanizer).
