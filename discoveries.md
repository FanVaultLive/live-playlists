# Recent searches

I save my AI searches here and move them to my playlists and discard what I don't want.  What is interesting is some of these sounds and musicians are from podcasts and radio shows that leads to literally hours of related music and musicians.  Instead of being spotify feed use SmarBundle rifle shot to find and save free sounds, create playlists and share them with famuly and friends.

# FanVault discovery report — Modern reggae + rare Bob Marley / Jimmy Cliff

- **Search date:** 2026-12-16
- **Fan request:** Modern reggae or reggae-inspired music for a Bob Marley / Jimmy Cliff fan, plus obscure live shows, radio broadcasts and sessions (not the same old hits).
- **Selected sources:** RSSAmp, MusicBrainz, ListenBrainz, Known RSS feeds
- **Plan files:** `agent.md` and `sources.md` were not present as files. The pasted prompt (draft V1) and the pasted source checklist were used in their place.

## Queries

| Source | Query / endpoint | Outcome |
|---|---|---|
| RSSAmp | `https://rssamp.com/api/search?q=reggae` | Failed (robots disallowed) |
| RSSAmp | `https://rssamp.com/search?q=reggae` | OK — 40 posts, 20 blogs (page 1) |
| RSSAmp | `search?q=bob+marley+live` | OK — 73 results (about 45 visible) |
| RSSAmp | `search?q=jimmy+cliff` | OK — 122 results (40 visible) |
| RSSAmp | `search?q=roots+reggae+new+album` | OK |
| RSSAmp | `search?q=wailers+1973` | OK |
| RSSAmp | `search?q=chronixx` | OK |
| MusicBrainz | `/ws/2/release-group?query=artist:"Bob Marley" AND secondarytype:live` | Failed (robots disallowed) |
| MusicBrainz | `/search?query=Bob+Marley+live&type=release_group` | Failed (robots disallowed) |
| ListenBrainz | `listenbrainz.org/` | Only page metadata returned (JS app) |
| ListenBrainz | `api.listenbrainz.org/1/explore/fresh-releases/?days=90` | Server error |
| ListenBrainz | `api.listenbrainz.org/1/explore/fresh-releases/?days=30` | Partial: first 100k of 3.8M chars read; no reggae-tagged releases in that part |
| Known RSS feeds | — | No feeds supplied |

## Access failures

- **MusicBrainz:** Both the API and the web search were blocked. **No MusicBrainz IDs were verified.** Run these again from a normal browser to get MBIDs.
- **ListenBrainz:** The workspace network blocks the shell from reaching `api.listenbrainz.org`. The fetch tool returned only a truncated part of the fresh-releases feed, so this source is **inconclusive**, not empty.
- **RSSAmp API:** Blocked. The public search interface worked and supplied every result below.
- **Known RSS feeds:** None were supplied, so nothing was read.
- Also blocked while checking: punknews.org (the original Hammersmith article). Other sources confirmed that release.

No unselected sources were substituted. Every result came from RSSAmp, or from the original publisher page that an RSSAmp entry linked to.

---

## A. Rare / obscure Bob Marley & The Wailers

### A1. Bob Marley and The Wailers — BBC Sessions 1973
- **Recorded:** June and November 1973, London (BBC). The June session includes Bunny Wailer and Peter Tosh. The November session has no Bunny Wailer.
- **Setlist:** Concrete Jungle, Rastaman Chant, Slave Driver / Kinky Reggae, Can't Blame the Youth, Get Up Stand Up
- **Posted:** Internet Archive upload 2026-11-01 (post date, not a release date)
- **Source URL:** https://rssamp.com/archive-org/read?p=https%3A%2F%2Farchive.org%2Fdetails%2Fwailers1973-bbc.prefm.flac16
- **Original publisher:** https://archive.org/details/wailers1973-bbc.prefm.flac16
- **Why it matches:** This is the original trio-era Wailers on radio, far from the greatest-hits set.
- **Type:** **Recording** (streams on the page). This is a fan upload from a pre-FM reel. **It is not verified as an authorized release.** The page states no license.

### A2. Bob Marley & The Wailers — Live at Ahoy Hallen, Rotterdam, 1978-07-07 (FM)
- **Show date:** 1978-07-07 (Kaya tour). 15 tracks, about 1h29. Includes Running Away > Crazy Baldhead and Talks To Crowd.
- **Posted:** Internet Archive upload 2026-10-31
- **Source URL:** https://rssamp.com/archive-org/read?p=https%3A%2F%2Farchive.org%2Fdetails%2Fbobmarley1978-07-07.fm.flac16
- **Original publisher:** https://archive.org/details/bobmarley1978-07-07.fm.flac16
- **Why it matches:** A complete Dutch FM broadcast of a full concert.
- **Type:** **Recording** (streams on the page). This is a fan upload of an FM broadcast. **It is not verified as an authorized release.**

### A3. *Roots, Rock, Reggae: Live at the Hammersmith Odeon* (official archival release)
- **Recorded:** June 15–18, 1976, Hammersmith Odeon, London (Rastaman Vibration tour)
- **Release date (verified):** 2026-08-14. Formats: 2LP, 2CD, and digital including Dolby Atmos. 18 previously unreleased tracks, newly mixed from the multitracks.
- **Source URL:** https://rssamp.com/udiscovermusic-jp/read?p=https%3A%2F%2Fwww.udiscovermusic.jp%2F%3Fp%3D158334
- **Original publisher:** https://www.udiscovermusic.jp/?p=158334 (uDiscover Music Japan, posted 2026-08-22)
- **More coverage:** Record Collector review https://recordcollectormag.com/?p=217576 · Spectrum Culture https://spectrumculture.com/?p=119758
- **Why it matches:** This is the official, authorized way to hear rare 1976 Marley live material.
- **Type:** **Text-only** (articles about a real release). The authorized listening link has not been verified. The uDiscover store header lists "Skip Marley", which looks like a page error.

### A4. Bob Marley & The Wailers — Live in Sydney, 1979 (Horden Pavilion)
- **Recorded:** April 27, 1979, according to the description
- **Source URL:** https://rssamp.com/soul-of-sydney-feel-good-funk-radio/read?p=tag%3Asoundcloud%2C2010%3Atracks%2F533288685
- **Original:** SoundCloud track (URL not shown)
- **Type:** **Recording claimed. Not opened or verified.** The rights status is unknown.

### A5. Radio shows that play rare Marley live cuts
- **Reggae Frequency 113 / 115 / 119 / 121** (Dub Reggae International). These include Kinky Reggae (Live Boston '78), Slave Driver (Live 1973), Want More (Live LA 1976) and Them Belly Full (Oakland 1979). Air dates unverified.
  - https://rssamp.com/dub-reggae-international/read?p=14560190 · …p=14602218 · …p=14713803 · …p=14765518
- **Bootleggers Beware, Episode 40 (2025-11-22).** Includes Marley at the Oakland Auditorium. https://www.podomatic.com/podcasts/bootleggersbeware/episodes/2025-11-23T14_39_50-08_00
- **Type:** Radio-show recordings with a playlist match only. The individual tracks are unverified.

---

## B. Rare / obscure Jimmy Cliff

### B1. Jimmy Cliff — 1978-11-11, Chicago, IL (FM)
- **Show date:** 1978-11-11. Blog post dated 2026-11-11.
- **Source URL:** https://rssamp.com/so-many-roads-boots-blogspot-com/read?p=tag%3Ablogger.com%2C1999%3Ablog-8192743848901550220.post-2965531095874457281
- **Original publisher:** https://so-many-roads-boots.blogspot.com/2026/11/jimmy-cliff-1978-11-11-chicago-il-fm.html
- **Why it matches:** A rare full-concert FM broadcast.
- **Type:** **Metadata-only** from RSSAmp. No setlist or venue was visible. This is a bootleg blog, so there is **no authorized listening link**. Downloads were not checked, per the no-downloads rule.

### B2. SNL S06E09 — Sally Kellerman / Jimmy Cliff (aired 2/7/81)
- **Podcast posted:** 2026-07-21
- **Source URL:** https://rssamp.com/the-not-ready-for-prime-time-project-an-snl-retrospective/read?p=Buzzsprout-19515292
- **Original publisher:** Buzzsprout episode (The Not Ready for Prime Time Project)
- **Type:** A **retrospective podcast about the 1981 TV appearance, not the performance audio**. The songs performed were not stated.

### B3. Radio features and tributes (Cliff died 24 Nov 2025, as Urpeko Bonbarda reports)
- **Maggot Brain – Let The Power Fall** (Radio Campus Tours 99.5 FM, French). A tribute with interview excerpts. https://www.radiocampustours.com/?p=82681
- **Maggot Brain – Many Rivers To Cross** (same station). https://www.radiocampustours.com/?p=82935
- **Jimmy Cliff y Jamaica antes de Bob Marley** (Sofá Sonoro, Spanish). The pre-Marley history. https://rssamp.com/sofa-sonoro/read?p=d22c7dd0-255e-57ff-a0ba-146604ff8d89
- **Song 182: "Many Rivers to Cross"** (A History of Rock Music in 500 Songs). https://rssamp.com/a-history-of-rock-music-in-500-songs/read?p=73c94255-aee0-559b-835c-3b89d09943aa
- **Third World interview** (The Cut Live Podcast). The band talks about playing with Cliff. https://rssamp.com/the-cut-live-podcast/read?p=thecutlivepodcast.podbean.com%2Fbb0a2d7f-f506-3034-808f-2a2fac69c2b5
- **Dr. Wood's Soundsystem tribute vinyl set (2025-11-25).** https://www.podomatic.com/podcasts/woodvinyl/episodes/2025-11-25T13_31_45-08_00
- **Type:** Audio episodes (spoken word or radio). Post dates are mostly unverified.

---

## C. Modern reggae and reggae-inspired music (2025–2026)

Release dates below come from the show notes of *Karen's Roots & Toots* (traxfm.org). Only the Ky-Mani Marley show was opened and checked. The others are taken from RSSAmp search listings.

| Artist — Title | Release date | Status | Source |
|---|---|---|---|
| **Ky-Mani Marley — *Love & Energy*** (album) | 2026-08-28 (verified in show notes) | Text + radio preview | https://rssamp.com/trax-the-original-pirates/read?p=14668875 · audio: https://hearthis.at/k8bdngt4/karens-roots-toots-reggae-show-on-wwwtraxfmorg-13th-sept-2026/ |
| Gentleman — *Gratitude* | 2026-08-28 (listing) | Text-only | https://rssamp.com/trax-the-original-pirates/read?p=14680753 |
| Anthony B — *World of Love* | 2026-09-04 (listing) | Text-only | https://rssamp.com/trax-the-original-pirates/read?p=14689121 |
| Soul Revivers — *Holding it Down* | 2026-08-28 (listing) | Text-only | https://rssamp.com/trax-the-original-pirates/read?p=14660232 |
| Prezident Brown — *Hook Line & Sinker* | 2026-10-30 (listing) | Text-only | https://rssamp.com/trax-the-original-pirates/read?p=14754584 |
| Lasai — *Moving in Silence* | 2026-11-27 (listing) | Text-only | https://rssamp.com/trax-the-original-pirates/read?p=14793010 |
| Chronixx — *Exile* (Grammy-nominated; Brooklyn shows Nov 2026) | Unverified | Text-only | NYT 2026-11-28: https://www.nytimes.com/2026/11/28/arts/music/chronixx-roots-reggae-revivalist-returns-from-exile.html |
| Papa Michigan — *So Many Roads* | Unverified | Text-only | https://sflcn.com/?p=103941 |
| UB40 — *Unstoppable* | Unverified | Text-only | https://retropopmagazine.com/?p=50460 |
| Dubwiser — *A Part of Everything* (EP) | Unverified (winter 2026) | Text-only | https://www.godisinthetvzine.co.uk/?p=280303 |
| Reggae Roast & Earl 16 — "Carry On" | 2026 (from title) | Text-only | https://rssamp.com/reggaeunite-blogspot-com/read?p=tag%3Ablogger.com%2C1999%3Ablog-8446263439638008707.post-38655003268857522 |
| Azizzi Romeo — *Signs of the Time* (interview) | Episode 2026-10-10 | Audio interview | https://www.podomatic.com/podcasts/reggaemoods/episodes/2026-10-10T00_00_00-07_00 |

**Why these match:** Ky-Mani Marley (Bob's son), Anthony B, Chronixx and Earl 16 carry on the roots and conscious tradition of Marley and Cliff. Gentleman and Dubwiser show how reggae has spread to Europe and into reggae-inspired music.

**Ongoing shows for new roots music:** *Reggae Moods Podcast* (weekly new releases) https://rssamp.com/reggae-moods-podcast · *Karen's Roots & Toots* https://rssamp.com/trax-the-original-pirates · *Big Love Reggae Radio Scotland* https://rssamp.com/big-love-reggae-radio-scotland

---

## Unknowns and caveats
- None of these results are fictional demos. All are real publications, but most RSSAmp listings show **no post date**.
- Archive.org and blog live recordings are fan-circulated. **Authorized status: not verified.** Only A3 (Hammersmith) is a confirmed official release.
- No MusicBrainz IDs, and no ListenBrainz data, were verified (see Access failures).
- Nothing was downloaded, published or written outside this report.

*My last FanVault discovery report was for one of my favorites: "Jerry Jeff Walker–style country rock*

**Search date:** 2026-12-16
**Fan brief:** New or up-and-coming musicians who sound like Jerry Jeff Walker: country rock with some hillbilly feel, good guitar and a solid backbeat. The fan wants them found through radio shows and broadcasts. **Excluded:** Billy Strings, The Wood Brothers, Bob Dylan.
**Selected sources:** RSSAmp, MusicBrainz, ListenBrainz, Known RSS feeds

Still working throught the following

  - **Ep. 249** (2026-05-04): an Ags Connolly special. Connolly is a UK classic-country singer, and the same blog reviewed his *Yesterday's Man* on 2026-10-30. https://rssamp.com/grateful-roots/read?p=Buzzsprout-19069819

### 6. SomaFM *Boot Liquor*, live Americana radio stream

- **Listen (live stream):** https://ice4.somafm.com/bootliquor-128-mp3

### 7. *Americana Podcast: The 51st State*, hosted by Robert Earl Keen
- **Found via:** RSSAmp → https://rssamp.com/americana-podcast
- **Original publisher:** https://americanapodcast.podbean.com
