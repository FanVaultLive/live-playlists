# Recent searches
I'll run the draft prompt as written: only RSSAmp is checked, so I'll search there for 1950s and early-60s beach, surf and exotica sounds and leave out the bands you excluded.

# FanVault discovery report: The Roves, beach sound from the 50s and early 60s

**Search date:** 2026-12-15
**Sources checked in sources.md:** RSSAmp (only one checked). MusicBrainz, ListenBrainz and known RSS feeds were not searched.
**Fan brief:** Liked The Roves' old beachy sound. No Beach Boys, Jack Johnson or Eagles. Wants music from the 1950s and early 60s, or modern takes on it.

## Queries run (RSSAmp public search, mostly filtered to Music)
`The Roves`, `Roves`, `surf`, `surf instrumental`, `doo-wop`, `exotica`, `rockabilly`, `hawaiian steel guitar`, `beach`, `Vintage Cool`

## Access failures
- **RSSAmp API** (`rssamp.com/api/search?q=`): blocked. The site's robots.txt doesn't allow automated fetching there. I used RSSAmp's public search pages instead (`/search` and `/search.md`). Every result below comes from those listings.
- **WFMU playlist for The Roves' session:** the page says "This playlist is not yet available."
- I didn't open the KEXP, radio1.rocks, archive.org or SomaFM pages. Their links are the ones RSSAmp lists. I didn't check that the audio plays.
- "Roves" searches pulled in a lot of noise, such as Karl Rove and Rove travel miles. I left those out.

## Results

### Seed: the band you found
**1. The Roves, live set and interview on WFMU's Michael Shelley show**
- Aired 2026-12-05; RSSAmp post date 2026-12-06
- Source: https://www.wfmu.org/playlists/shows/171285 · audio post listed at https://audioboom.com/posts/8989250
- Songs played: "I Don't Know Yet," "Fairtale," "When Grandpa Died," "Times That I've Wasted (Times Yet To Come)," "I Can't Let You In." All are live at WFMU.
- Why it matches: it's the band itself, interviewed by James and Tom Wing. Michael Shelley's show describes itself as covering pop in the widest sense. Upcoming guests include The Spongetones and The Cucumbers, so the show's feed is worth following for similar bands.
- Type: radio episode. Audio is listed but I didn't verify it plays. The WFMU tracklist isn't posted yet.

### 1950s and early 60s
**2. *Vintage Cool*, Radio 1 Timemachine (weekly "50's & 60's" show, Sep–Oct 2026)**
- Episodes dated 2026-09-04 through 2026-10-30, e.g. https://radio1.rocks/app/show/24221/vintage-cool-s2026e38
- Tracks in the listings: Ann Cole – "Summer Nights"; Chan Romero – "Hippy Hippy Shake"; The Champs – "Panic Button"; Jay Brown & The Jets – "Hanky Panky"; Jeff Daniels – "Uh-Huh-Huh."
- Why it matches: rockabilly, R&B and early rock'n'roll from that era.
- Caveats: the years shown in the tracklists are compilation reissue dates, not original release dates. One episode (S26E42, Oct 16) is mostly 2026 tracks.
- Type: radio show listing with tracklists. Audio not verified.

**3. "Doo-Wop Groups Get Soul," WFMU *Downtown Soulville* (guest DJ Gaylord Fields)**
- Aired 2025-10-24 · https://www.wfmu.org/playlists/shows/157300
- Artists: The Penguins, The Shirelles, The Marcels, The Olympics. The playlist itself notes their 1954–61 hits.
- Why it matches: vocal-group sound from the 50s and early 60s, without the Beach Boys.
- Type: playlist page (text). WFMU usually keeps an audio archive, but I didn't verify one for this show.

**4. "We're Not The Jet Set," WFMU *Honky Tonk Radio Girl with Becky***
- Aired 2026-07-01 · https://www.wfmu.org/playlists/shows/165955
- Tracks: Les Surfs – "Shoop Shoop Song," Les Vautours – "Ya Ya Twist," Les Pirates – "Twist Twist Baby," Les Champions – "Hello Mary Lou."
- Why it matches: early-60s twist and French yé-yé. It's period-correct and a less-traveled route than the American beach sound.
- Type: playlist page (text). Audio not verified.

**5. SomaFM *Illinois Street Lounge***
- http://somafm.com/illstreet.pls (no date: it's a live stream)
- The listing describes it as classic bachelor-pad music, playful exotica and vintage sounds.
- Why it matches: exotica and lounge are the tiki side of the beach sound.
- Type: live radio stream. I didn't verify its content.

**6. Felix Mendelssohn's Hawaiian Serenaders – "Who's Taking You Home To-Night?" (78rpm transfer)**
- Posted 2026-09-26. **Release date not verified** (Parlophone F 1690).
- Source: https://archive.org/details/78_whos-taking-you-home-tonight_felix-mendelssohns-hawaiian-serenaders
- Why it matches: Hawaiian steel guitar. It's probably earlier than the 50s, so it may fall outside your range.
- Type: recording (78 digitized from a private collection).

### Modern takes
**7. La Luz, KEXP session**
- Posted 2015-09-25 · http://media.kexp.org/podcasts/instudio/media/2015-09-24_la_luz_08-06-15_full_performance.mp3
- A Seattle surf-rock quartet playing songs from *Weirdo Shrine*. Type: recording.

**8. M. Ward, KEXP session**
- Posted 2016-03-30 · http://media.kexp.org/podcasts/instudio/media/2016-03-24_m_ward_01-12-16_full_performance.mp3
- Songs from *More Rain*, which KEXP calls a doo-wop-influenced album. Type: recording.

**9. Chemtrails, KEXP session**
- Posted 2019-05-24 · https://omny.fm/shows/kexp-live-performances-podcast/chemtrails
- A London garage-surf band. Type: recording.

**10. Say Sue Me, KEXP session**
- Posted 2020-03-27 · https://omny.fm/shows/kexp-live-performances-podcast/say-sue-me
- Indie rock with a surf feel, from Busan. It's a looser fit than the others. Type: recording.

## Notes
- **Left out:** Nada Surf, Beach Fossils, the beach-house DJ mixes and the "Channel Surfing" netlabel releases. They matched the keyword but not the sound. Nothing from your excluded bands came up.
- **Fictional items:** none appeared in the results. (Fictional "Listener" feeds from fanvaultlive.github.io do show up on RSSAmp's home page.)
- **Unknowns:** most original release dates and audio links are unverified, as marked on each result above.

---

Some things I noticed about the draft prompt while running it:
- The API endpoint it names is blocked to automated tools, so the prompt could name `rssamp.com/search.md?q=…&kind=music` as the method to use. The Music filter got rid of most of the noise.
- A short band name like "Roves" brings back unrelated results. The prompt could tell the agent to search on genre or era words from agent.md as well as the band's name.
- The radio tracklists show reissue years, not original years, so it's worth telling the agent outright not to treat a tracklist year as the release date.


Second Results

I'll run your V1 discovery prompt as written. Your interests note stands in for agent.md and your checked list stands in for sources.md. I'll search RSSAmp, MusicBrainz and ListenBrainz read-only, then put the results in the report format you specified.

Now ListenBrainz's similar-artist data for the two anchor artists.

# FanVault discovery report

**Search date:** 2026-12-15 (UTC)
**Fan profile:** soulful guitar in the vein of Hermanos Gutiérrez, City of the Sun and Jack Johnson. Eagles and Jackson Browne are fine. Beach Boys are excluded.
**Selected sources:** RSSAmp, MusicBrainz, ListenBrainz, Known RSS feeds
**Access:** read-only, through a cloud browser. Nothing was downloaded, written or published.

## Queries

| Source | Query |
|---|---|
| RSSAmp | `instrumental guitar` (all kinds), plus `soulful guitar`, `cinematic guitar` and `acoustic surf`, each limited to music results |
| MusicBrainz | Artist lookups for `Hermanos Gutierrez` and `"City of the Sun"`; a tag search for `instrumental` AND `desert rock` |
| ListenBrainz | Artist pages for Hermanos Gutiérrez (MBID 82b922a4…) and City of the Sun (MBID 055012f8…) |

## Access failures

- **MusicBrainz:** The search said the server was busy three times. Retrying the Hermanos Gutiérrez lookup with a plain query worked. The `spaghetti western` tag search was not retried.
- **ListenBrainz:** A site banner says statistics are currently unstable. The Similar Artists section on the Hermanos Gutiérrez page was empty on two loads.
- **Known RSS feeds:** This box is checked but no feed URLs were supplied, so nothing was read.
- **Jack Johnson:** I didn't look him up on his own. He appears only through his collaborations with Hermanos Gutiérrez.

## Results

### Strongest matches

| Artist / title | Date | Source | Why it matches | Type |
|---|---|---|---|---|
| Jack Johnson & Hermanos Gutiérrez, *Hold On To The Light* (single) | 2025-11-07 (release date) | [ListenBrainz](https://listenbrainz.org/album/5f375729-562e-4161-9c9c-106a233c1592) | Two of your three anchor artists working together | Metadata only; listening link not verified |
| Jack Johnson & Hermanos Gutiérrez, *Drink The Water (from the SURFILMUSIC Soundtrack)* | 2026-03-13 (release date) | [ListenBrainz](https://listenbrainz.org/album/923a10e7-9275-47e5-8e25-255378bab244) | The same pairing, from a surf film soundtrack | Metadata only |
| Hermanos Gutiérrez, *Los Ojos Del Cóndor* (album) | 2026-09-25 (release date) | [ListenBrainz](https://listenbrainz.org/album/5df27fb0-451d-4ef8-b3cc-a1af82c33e90) | Their newest album. ListenBrainz's summary says it is their seventh, on Easy Eye Sound | Metadata only |
| Hermanos Gutiérrez feat. Leon Bridges, *Elegantly Wasted* | 2025-07-17 (release date) | [ListenBrainz](https://listenbrainz.org/album/71b61c67-8f52-40fd-a9ba-821fd3df107b) | Their guitar with a soul vocalist | Metadata only |
| City of the Sun, *Under the Moon* (album) | 2026-04-24 (release date) | [ListenBrainz](https://listenbrainz.org/album/07b20f2d-f626-4785-8c8a-35d2352b79a3) | New album from one of your anchor artists | Metadata only |
| City of the Sun, *Audiotree Live* (live EP) | 2026-05-22 (release date) | [ListenBrainz](https://listenbrainz.org/album/841141b6-7756-4812-b68e-38d940bd997a) | Live recording from an anchor artist | Metadata only |

### Similar artists from ListenBrainz (City of the Sun page)

This list comes from ListenBrainz's own similarity data, not from your personal listening. These are the closest fits for soulful guitar:

- **Kaki King**: percussive solo acoustic guitar
- **Gustavo Santaolalla**: spare, cinematic guitar with Latin roots
- **Balmorhea**: acoustic and post-rock instrumentals

The rest lean toward ambient or post-rock: Lights & Motion, Hammock, The American Dollar, This Will Destroy You and Helios. They're a weaker fit if you want warmth over atmosphere. The full list is on the [City of the Sun ListenBrainz page](https://listenbrainz.org/artist/055012f8-421f-448e-9741-23e8d82638f2/).

### RSSAmp finds

For these, the dates are when the feed posted them, not release dates. I didn't open the original publisher pages, so every listening link below is the one the feed gave and is unverified.

| Artist / title | Post date | Feed link | Why it matches | Type |
|---|---|---|---|---|
| Rodrigo y Gabriela, KEXP session (includes "Electric Soul") | 2019-08-14 (recorded 2019-07-14) | [omny.fm](https://omny.fm/shows/kexp-live-performances-podcast/rodrigo-y-gabriela) | A Mexican acoustic guitar duo, the closest relative to Hermanos Gutiérrez in these results | Recording (podcast) |
| Delvon Lamarr Organ Trio, KEXP session | 2017-07-26 (recorded 2017-05-13) | [kexp.org audio](http://media.kexp.org/podcasts/instudio/media/2017-07-20_delvon_lamarr_organ_trio_05-13-17_full_performance.mp3) | Instrumental soul with prominent guitar from Jimmy James | Recording (direct MP3 in the feed; not downloaded) |
| Little Barrie & Malcolm Catto, live on KEXP | 2026-01-15 (recorded 2025-12-03) | [omny.fm](https://omny.fm/shows/kexp-live-performances-podcast/little-barrie-malcolm-catto-live-on-kexp) | Soulful, groove-based guitar trio | Recording (podcast) |
| Mdou Moctar, KEXP session | 2019-10-16 (recorded 2018-05-25) | [omny.fm](https://omny.fm/shows/kexp-live-performances-podcast/mdou-moctar) | Hypnotic, soulful Saharan electric guitar | Recording (podcast) |
| Stan Leonard (independent artist feed) | Not verified | [rssamp.com/stan-leonard](https://rssamp.com/stan-leonard) | Self-described composed and improvised instrumental guitar with a Spanish feel | Artist feed; individual releases not checked |
| *Strings for Palestine*, review of a various-artists album | 2026-12-08 | [Americana UK](https://americana-uk.com/strings-for-palestine-various-artists-my-heart-keeps-walking-towards-you) | A review of a 27-track album of acoustic guitar instrumentals, useful for spotting players | Text only (review) |
| Sascha Ende feat. Folkshade, *Still the River Knows* | 2026-08-11 | [feed item](https://funk.firobe.fr/library/tracks/168296) | Fingerpicked acoustic guitar folk | Recording, but Creative Commons library music rather than an artist release |
| Bernard Karrenbauer, *Wild Heart in the Plight* | Not verified | [rssamp.com page](https://rssamp.com/wild-heart-in-the-plight) | Raw guitar and vocals from an independent artist | Recording claimed (Wavlake); not verified |

### Weak or excluded

- **MusicBrainz `desert rock` + `instrumental` tag search:** This mostly returned stoner and heavy rock (Karma to Burn, King Bong and others), so it's a poor match. Two partial fits:
  - **Yawning Man** (tagged desert, psychedelic and instrumental)
  - **Sheverb** (tagged surf rock and desert rock)
- **"Sala Sin Pausa (guitar demo)" on Internet Archive:** Excluded. It is a demo that promotes a paid guitar-parts service, and I couldn't confirm it's a real release.
- **RSSAmp noise:** Wikipedia and Wikidata edit logs, software deals, a site offering portable versions of commercial software, and Reddit threads. None of these are results.

## Notes on the V1 prompt

1. **Known RSS feeds:** Either tell the agent to skip this source quietly when no feeds are listed, or make supplying feeds a requirement before the box can be checked.
2. **RSSAmp:** Default to adding `&kind=music` (and maybe `kind=audio`). The unfiltered search returned mostly Wikipedia edit logs and gear news.
3. **MusicBrainz:** Point the agent at the JSON web service (`/ws/2/artist/?query=…&fmt=json`) rather than the HTML search page. Add a rule to retry once when the server is busy.
4. **ListenBrainz:** The artist page's Similar Artists section was the most useful discovery here, so name it in the prompt. Add a fallback for when it's empty.
5. **Anchor artists:** Have the agent look up each one's MusicBrainz ID first. The ListenBrainz step needs those IDs.


Original search

I'll run the discovery against RSSAmp only, since that's the one source you checked.

I ran the discovery on RSSAmp only, since it was the one source you checked, and got 10 results. Some details are still unconfirmed and are marked that way in the report. The report is in **discovery-report-2026-12-15.md**, ready for you to review and copy into discoveries.md.

**What I found:**
- **New Hermanos Gutiérrez music:** a radio show from September 2026 mentions "Los Andes," and a podcast from January 2026 mentions new music from Hermanos Gutiérrez and Jack Johnson together. Neither post gives a release date or a track title, so I marked both as unconfirmed.
- **City of the Sun:** an interview with their guitarist, John Pita, on Vintage Guitar's "Have Guitar Will Travel" podcast.
- **Similar guitar music to try:** Tommy Guerrero (strongest lead), Yeobo, Khruangbin, Tom Misch, Delicate Steve and Goblyns. Each one is either compared to Hermanos Gutiérrez or played next to them on radio shows and mixes.

**Limits of this run:**
- I didn't open the original publisher pages. Everything comes from RSSAmp's titles and summaries, so the report doesn't count anything as a verified recording yet.
- The broad search "soulful instrumental guitar" turned up nothing useful.
- I didn't search for anything close to the Eagles or Jackson Browne.
- My first attempts to reach RSSAmp were blocked, so I ran the same searches through a browser instead. No results were lost.

Checking MusicBrainz in the next run would confirm whether "Los Andes" and the Jack Johnson track are real releases, and when they came out.

The public demo may also lack an upload function. If nothing appears, the only reliable check is a short test build of each editor with your real upload function, done later outside this research-only stage.
