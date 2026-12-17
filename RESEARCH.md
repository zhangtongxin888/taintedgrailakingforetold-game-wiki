# RESEARCH — Tainted Grail: A King Foretold (Steam AppID 5636180)

Site: https://taintedgrailakingforetold-game.wiki
Fetched live: 16 December 2026, about 19:40–19:55 America/New_York (box clock 17 December 08:40–08:55 CST).
Raw captures are in `research/raw/`.

## Sources

| ID | Source | URL | Local capture | Notes |
|---|---|---|---|---|
| S1 | Steam Store API appdetails | https://store.steampowered.com/api/appdetails?appids=5636180&l=english&cc=us | research/raw/appdetails-5636180.json | success: true |
| S2 | Steam store page | https://store.steampowered.com/app/5636180/ | research/raw/store-5636180.html, store-5636180.txt | The "About This Game" text is delivered as images, not text |
| S2i | Store description images (official, app 5636180) | https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/5636180/extras/<hash>.avif | research/raw/desc/*.avif | 8 images; text transcribed below |
| S3 | Steam news API for app 5636180 | https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=5636180&count=10 | research/raw/news-5636180.json | 1 item: an external Rock Paper Shotgun headline |
| S4 | Official announcement on the **Tainted Grail: The Fall of Avalon** news hub (app 1466060), "Tainted Grail: A King Foretold – Official Announcement (+ Free DLC!)", 15 Dec 2026 17:01 UTC (12:01 EST) | https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1851729137134105 | research/raw/news-1466060.json, news-1466060.txt | Signed Questline / Awaken Realms |
| S5 | Official announcement on the **Tainted Grail: Conquest** news hub (app 1199030), "Tainted Grail: A King Foretold - Official Announcement", 15 Dec 2026 17:04 UTC (12:04 EST) | https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/1851729137134416 | research/raw/news-1199030.json, news-1199030.txt | Signed Questline / Awaken Realms |
| S6 | Gematsu, 15 Dec 2026 | https://www.gematsu.com/2026/12/tainted-grail-a-king-foretold-announced-for-ps5-xbox-series-and-pc | research/raw/www.gematsu.com.html | Press. Used only to corroborate; adds "Microsoft Store" |
| S7 | Noisy Pixel | https://noisypixel.net/tainted-grail-a-king-foretold-spring-2027-release-gameplay-details/ | research/raw/noisypixel.net.html | Press. Corroboration only |
| S8 | Official Tainted Grail website (linked from S2) | https://www.taintedgrail.com/#home | research/raw/taintedgrail-com.html | Fetched; the HTML contains no "King Foretold" text (probably rendered by JavaScript). Not used for facts |
| S9 | Gamefound Collector's Edition page (linked from S4) | https://gamefound.com/en/projects/awaken-realms/TG-a-king-foretold-digital-game-collectors-edition | research/raw/gamefound.html | HTTP 403 to curl. Not used; Collector's Edition facts come from S4/S5 |
| S10 | Google autocomplete | https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=tainted+grail+a+king+foretold | research/raw/suggest.txt | Intent evidence only |

Identity check: S1 returns `name: "Tainted Grail: A King Foretold"`, `steam_appid: 5636180`. No facts were taken from The Fall of Avalon (1466060) or Conquest (1199030) store records; those hubs were used only for their official *A King Foretold* announcement posts (S4, S5). The board game was not used.

## Verified facts (AppID 5636180)

| Fact | Value | Source |
|---|---|---|
| Title | Tainted Grail: A King Foretold | S1, S2 |
| Type | game | S1 |
| Developer | Questline | S1, S2 |
| Publisher | Awaken Realms | S1, S2 |
| Franchise | Tainted Grail | S2 |
| Release status on Steam | Coming soon; release date "To be announced"; "This game is not yet available on Steam" | S1, S2 |
| Announced release window | Spring 2027 (exact date not announced; studio says wishlist to hear "the exact release date") | S4, S5 |
| Announced price | $29.99 (or regional equivalent) | S4, S5 |
| Announced platforms | PC, PlayStation 5 and Xbox Series X/S | S4, S5 |
| Steam platform flags | windows: true, mac: false, linux: false | S1 |
| Microsoft Store | Named only by press (S6, S7) as the PC store alongside Steam. Not in S1/S4/S5, so the site says PC without naming Microsoft Store as confirmed | S6, S7 |
| Price on Steam store | None listed (no package; not yet available) | S1, S2 |
| Genres | Action, Adventure, Indie, RPG | S1 |
| User tags (top) | RPG, Adventure, Open World, Dark Fantasy, First-Person, Action, Character Customization, Exploration, Singleplayer, Third Person, Action RPG, Choices Matter, Story Rich, Nonlinear, Immersive, Indie, Gore, Violent, Multiple Endings, Survival Horror | S2 |
| Categories | Single-player; Full controller support; DualShock Controller Support; DualSense Controller Support; Family Sharing | S1 |
| Controller | controller_support: "full" | S1 |
| Multiplayer / co-op | Not listed. Only Single-player and Family Sharing categories | S1 |
| Languages | 12: English (interface, full audio, subtitles); French, Italian, German, Spanish - Spain, Traditional Chinese, Simplified Chinese, Czech, Japanese, Polish, Portuguese - Brazil, Russian (interface and subtitles) | S1, S2 |
| Reviews | No user reviews | S2 |
| Free? | is_free: false | S1 |
| Required age | 0 on Steam; content note: "This is a dark fantasy game, you can expect combat with blood and moderate brutality and some dark tropes in storyline." DEJUS 14, Steam Germany 16 | S1 |
| Support | support@questline.dev | S1 |
| Official website | https://www.taintedgrail.com/#home | S1 |
| Official social links on store | Discord https://discord.gg/Hn5zJYV ; Reddit https://www.reddit.com/r/TaintedGrailDigital/ ; X https://x.com/TaintedGrail_AR ; Bilibili https://space.bilibili.com/3546861547817449 | S2 |
| Trailer | One movie: "Reveal Trailer - Tainted Grail: A King Foretold" (id 257547745) | S1 |
| Screenshots | 9 official screenshots | S1 |
| Short description | "The final Tainted Grail adventure: a standalone dark fantasy RPG, a tale told outside of time. Venture into the heart of the Wyrdness, a realm of immortals fascinated by mortal life. Glide, grapple and climb through a vertical open world, shape your own combat style and uncover the secrets of Death." | S1 |

### System requirements (S1, Windows)

| | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 64-bit | Windows 10/11 (64-bit) |
| Processor | i5 8th gen or AMD equivalent | i7 13th gen |
| Memory | 12 GB RAM | 16 GB RAM |
| Graphics | GTX 1060 6GB or AMD equivalent | RTX 2070 Super |
| DirectX | Version 11 | Version 11 |
| Storage | 31 GB available space | 31 GB available space |
| Notes | Low settings, 30 FPS, Full HD, SSD Strongly Recommended | Ultra settings, 60 FPS, Full HD, SSD Strongly Recommended |

Both rows also say "Requires a 64-bit processor and operating system". Mac and Linux requirement blocks are empty.

### Store description images, transcribed (S2i)

1. Key art with the logo "TAINTED GRAIL / A KING FORETOLD".
2. "WELCOME TO TAINTED GRAIL: A KING FORETOLD — Explore the primordial Wyrdness in a tale told outside of time. This is the final adventure in the universe of Tainted Grail, acclaimed by players as a \"true RPG\" saga. A King Foretold builds on everything players loved about Fall of Avalon and takes it even further. New to Tainted Grail? There is no better place to begin. At its heart, this is an old-school RPG: true freedom of exploration and deep customization. Let this be your first step into this world. Hopefully, it won't be your last. Returning to the world of Tainted Grail? You'll feel right at home. A King Foretold builds on everything you know, with more ways to play, a vastly expanded crafting system that lets you create your own spells, and greater freedom to explore. It's also our final video game adventure in this universe, so we've poured everything we have into it."
3. "KEY FEATURES — A complete standalone adventure: 20-25 hours of gameplay, a vast open world and 50 dungeons to explore. No prior Tainted Grail experience needed. Vertical open-world exploration: Glide, grapple and climb your way across floating islands, sheer cliffs and multi-level dungeons. Craft your own kind of power: New crafting systems let you customize weapons, equipment and spells to suit your playstyle, with countless combinations to discover. Story of immortality and death: A fully voiced, dark narrative with no easy answers and no clear-cut heroes or villains. Your decisions will have a real impact. True RPG experience: No hand-holding, no filler. Step into the world and make it yours, at your own pace and on your own terms."
4. "THE FAMILIAR, MADE STRANGE — The Fore-Dwellers are an ancient, immortal race that thrived on Avalon long before humans arrived. Their homeland, Tuathan, is older than Avalon itself. Fascinated by mortality, they reshaped parts of it in the image of human life, copying buildings, rituals and faces. Whether they succeeded is for you to judge. Breathing ruins. Living stone. Bleeding trees. Floating landmasses."
5. "REACH NEW HEIGHTS — In Tuathan, traversal is an adventure of its own and a pillar of everything you do. Scale impossible heights with the Spectral Grapple, soar between floating islands using your Phantom Glide and reach the unreachable through the Kindred Bond. Spot an island drifting in the sky? Find your way up. The world is yours to explore, and the curious will be rewarded."
6. "CRAFT YOUR OWN STYLE — Crafting lies at the very heart of your journey. Socket magical Aspects into your equipment and shape every piece to match the way you fight. Build spells from their raw components instead of choosing from fixed lists. Who you become is defined by what you create, in every sense." The crafting UI in this image shows labels: "EARTH PROJECTILE III", "BASE Glyph of Protection", "HEAVY CAST MODIFIER Sigil of Expansion", "POWER SOURCE Earth", "SPELL MODIFIER Optional", "Cost: PRIMAL EARTH ESSENCE x2", "Damage modifier: x2.15", "Damage modifier (Heavy cast): x…", "Mana cost: 88", "Mana cost (Heavy cast): 14…", "Charges: 10", "Status: Erode", "Damage type: Earth". (Pre-release UI; numbers may change.)
7. "NEW ENEMIES, NEW POWERS — The Fore-Dwellers are formidable opponents, but you have your new powers too. Use the Kindred Bond to wreak havoc in battles, customize your skill wheel and develop your character through familiar RPG progression systems."
8. "BEGINNING AND THE END — A story of beginnings and endings, revealing both the origins and the ultimate fate of the world of Fall of Avalon. Meet the ambitious Prince and his pragmatic sister, Morgaine. Choose whose vision for the future to embrace, or follow your own."

### Official announcement facts (S4, S5)

- Standalone RPG; final big journey / farewell to the Tainted Grail universe.
- Coming Spring 2027 to PC, PlayStation 5 and Xbox Series X/S, priced at $29.99 (or regional equivalent).
- Tuathan: heart of the Wyrdness, homeland of the immortal Fore-Dwellers.
- Fact list: a vast new region (Tuathan); a brand-new main story arc, fully voiced; 50 dungeons to explore; new traversal systems; new crafting systems, including spellcrafting; new progression system and Fore-Dweller powers; fully standalone, with around 20-25+ hours of gameplay.
- Story: puts you "in the middle of the Fore-Dwellers' struggle to understand death, and the transformation it brings to their world."
- Demo: "the demo we're planning for February" (year not stated).
- Began as a planned DLC, grew into a standalone game; internally called "Tainted Grail 1.5".
- Collector's Edition, pre-order on Gamefound, limited to 1,000 copies: digital game code for PC, PlayStation 5 or Xbox Series X/S; Morgana statue 38 cm; mouse & keyboard pad 80 x 30 cm; hardcover artbook 100+ pages; steelcase Blu-ray size with 3D embossing; metal poster 42 x 30 cm; metal pin 6 x 6 cm; bottle opener magnet 10 x 4 cm.
- S4 only: free "Tuathan Bonus Content" DLC for owners of The Fall of Avalon (four armor sets: Blind Heresy, The Gilded Skull, Iron Penance, Silent Regalia) with patch v1.32 of The Fall of Avalon. This DLC is for The Fall of Avalon, not for A King Foretold.
- S5 only: addressed to Conquest fans; mentions familiar threads for those who know Conquest's story.
- Questline "is almost 100 people".

## Not announced / TBA (as of 16 Dec 2026)

- Exact release date (only "Spring 2027"; Steam shows "To be announced").
- Steam store price (none listed; $29.99 is the announced price from the official posts).
- Demo date beyond "February", demo platforms.
- Mac, Linux, Steam Deck support (Steam flags Mac and Linux false; Deck not mentioned).
- Console specs, console prices, editions other than the Collector's Edition, pre-order bonuses on Steam.
- Multiplayer / co-op (not listed).
- Achievements (none listed; game not released).
- Promo / redeem codes (none exist in sources).
- Classes, skill lists, weapon lists, dungeon names, boss list, ending count.
- Collector's Edition price (Gamefound page returned 403; not in announcement).

## Spelling note
The store description spells the sister "Morgaine"; the Collector's Edition list says "Morgana statue". Both spellings are kept as written by the source and not merged.
