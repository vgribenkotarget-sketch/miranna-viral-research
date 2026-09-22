# Reel #1 — "Cart of myths"

Format borrowed from the reference Reel (Google search → wire basket → sticker
products fly in), retooled for the women's-health umbrella.

## On-screen text

| Beat | Text |
|---|---|
| Search field (typed) | `how to lose weight fast` |
| Product tags | FAT BURNER $49 · METABOLISM BOOST $38 · JUMP ROPE $19 · INFRARED LAMP $249 · PROTEIN BARS $34 · DETOX TEA $27 |
| Cart chip | Added to cart · n/6 |
| Error dialog | **CART ERROR** — "None of this is the thing." · 6 items · $416 · 0 habits |
| Payoff | HERE'S THE ANNOYING PART / **Nothing in that cart has the answer.** / Sleep. Stress. How you eat. None of it has an Add to Cart button. / We turn the books on all of it into 12-minute listens. / MIRANNA |
| CTA | read the caption ↓ |

## Instagram caption

> $416 in the cart and it's still just Tuesday.
>
> Search "how to lose weight fast" and the internet hands you a checkout page.
> Fat burner. Metabolism booster. An infrared panel the size of a person.
> Detox tea. A jump rope you will use twice.
>
> The books keep landing somewhere far less purchasable:
>
> → Sleep — the one almost every author puts first
> → Stress, because "busy" is not a neutral setting
> → Eating enough earlier in the day, so 4pm isn't a negotiation
> → Walking. Free, boring, and the one that actually sticks
> → Your relationship with food, which no supplement is going to renegotiate for you
>
> None of it has an Add to Cart button. That's the annoying part, and also the
> cheap part.
>
> We read the books on all of this and turned them into 12-minute listens —
> Miranna, link in bio.
>
> Not medical advice, just what the books say. Save this for the next 1am
> search spiral.

### Hashtags

`#womenshealth #womenswellness #wellnessover30 #healthyhabits #nutritiontips
#selfcarethatworks #bookrecommendations #audiosummary #womensupportingwomen
#dietculture #intuitiveeating #habitbuilding`

## Alternate search-bar hooks (A/B)

Swap `SEARCH_QUERY` in `src/theme.ts`; everything else retimes automatically.

1. `how to lose weight fast`
2. `how to fix my hormones`
3. `why am i so tired all the time`
4. `how to stop the 3pm crash`
5. `best supplements for bloating`
6. `how to speed up my metabolism`

Queries 2 and 5 sit closest to medical territory — if either is used, keep the
payoff strictly on the "can't be bought" framing and do not add symptoms or
outcomes to the caption.

## Guardrails applied

- No diagnosis, treatment, dosage or clinical claim anywhere in the video or
  caption. The products are shown as *purchases*, never assessed as treatments.
- The payoff makes no promise about weight. Its claim is narrower and safe:
  these things cannot be bought.
- The listed habits are attributed to the books, not asserted as Miranna's
  findings, and the caption says outright it is not medical advice.
- No banned AI phrasing.

## Production notes

- Rendered silent-ish: only UI sound design (keystrokes, pops, clicks, cart
  ding, error buzz). **Add a trending audio track in the Instagram editor** and
  duck the built-in SFX to taste — Reels reach depends on library audio.
- 1080×1920, 30fps, 23.4s.
