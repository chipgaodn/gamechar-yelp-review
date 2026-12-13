# Thinking

## The brief, in my own words

Write a single line (at most 199 characters, in English) that reads like a
Yelp review, except the reviewer is a video game character and the business
being reviewed is the player who controls them. The line needs star-rating
energy, one concrete player habit as the butt of the joke, and the
character's own voice — petty, specific, and funny on first read. A judge
model compares lines pairwise on wit, voice, specificity, and how well the
star rating and review format do part of the joking.

## My angle

The reviewer is Gerald, a potion-shop keeper — an NPC whose entire
livelihood is selling healing items to a player who never uses them. The
habit is loot hoarding: the player stockpiles 99 potions "for the final
boss" and then dies to the weakest enemy in the game with a full bag.

I picked a shopkeeper rather than a hero or a boss because a shopkeeper's
complaint is naturally a customer-service complaint, which is exactly what
a Yelp review is. His pettiness is professional: the player is a bad
customer, not a bad hero. The signature "— Gerald, Potion Shop" sells the
format, like a business owner answering a review.

## Why the line works

- **One concrete habit, instantly recognisable:** every player has hoarded
  a consumable "for later" and then died with it unused. The joke needs no
  setup beyond the habit itself.
- **Escalation in one breath:** 99 potions, saved for the final boss,
  wasted on a level-1 rat. The gap between the grand plan and the pathetic
  death is the punchline.
- **The star rating does work:** one star out of five sets the verdict
  before the first word, and the closing line "I sell cures, not
  miracles" is the shopkeeper refusing to take responsibility for the
  player's choices — petty, in-character, and a second punchline.
- **Every word earns its place:** 139 characters, no filler. "Level-1"
  does real work (it makes the death embarrassing, not just unlucky);
  "with a full bag" is the detail that makes the hoarding absurd rather
  than abstract.

## The program

`main.py` (stdlib only) holds the line as a constant, validates it
(1–199 characters, single line, non-blank), writes it to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then reads the
file back and re-checks that what landed on disk matches the line exactly.
