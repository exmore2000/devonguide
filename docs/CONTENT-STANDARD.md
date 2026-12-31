# Just Devon: how content is added and kept consistent

This file is the house standard. It exists because content was once added to one
place and not another, and because several rounds of corrections were needed.
Follow it for every change.

## 1. Where content lives (one source of truth)

| Section | Edit this page (source of truth) | Copied to the home page by |
|---|---|---|
| Where to stay (incl. camping, glamping) | `where-to-stay/index.html` | `tools/sync_home.py` |
| Attractions and things to do | `attractions/index.html` | `tools/sync_home.py` |
| Eat & drink | `eat-drink/index.html` | `tools/sync_home.py` |
| Ideas by visitor (families, couples, solo) | `family/index.html` | `tools/sync_home.py` |

The home page (`index.html`, one big single-page app) holds its own embedded copy of
each section. **Never edit the list part of those sections in `index.html`.** Edit the
guide page, run the sync, run the check, commit both files.

Sections that are not synced yet (museums, markets, beaches, concerts-theatre,
coast-path, holiday-parks, area pages) are identical copies today: when you edit
one, edit the guide page *and* the matching `<section id="...">` in `index.html`
and run the check. Add them to `SYNCS` in `tools/sync_home.py` when convenient.

Other things that must change together:
- New entries also need the matching **search** to work: search reads the page, so
  nothing extra is needed as long as the entry is a normal `<li><b>..</b><span>..</span></li>`.
- Counts in text such as "over 200 campsites" or "over 200 attractions" on buttons.
- `sitemap.xml` for any new page. Add new pages to the check list in `tools/check_site.py`.
- The one-off and daily scheduled tasks edit specific files (see the scheduled tasks
  list); if you move content, update those task prompts.

## 2. Every change: the routine

1. Research first (section 4). Do not show a quick draft.
2. Edit the guide page only.
3. `python3 tools/sync_home.py` then `python3 tools/check_site.py` (must say 0 errors).
4. Look at it at 390 px and on a wide screen. Click the jump links, the By kind of trip
   links and a search. Check the page height and the entry counts, not just that it loads.
5. Branch, commit, push. Never commit to `main`. Never rewrite history.
6. Summarise and ask the owner: "Do you want me to open a pull request and merge ...?"
   Only open and merge after a Yes.

## 3. Entry style (all guides)

- Name, town, one or two plain sentences. **No prices. No dated offers.** Say
  "not stated" rather than guess.
- Postcode in brackets when known.
- Link the name to the place's **own website**. The official link replaces the map link.
- No own site found after trying properly: keep the place if it appears on booking or
  listing sites, use the map link and add: "No website of its own that I could find,
  so the link goes to a map."
- Keep unless closed. Remove only if closed, for sale, in administration, converted
  or genuinely no offering. If you can make a booking, it is open. Phone-only
  booking is fine ("Book by phone or enquiry.").
- Do not get round sites that block automated access. Mark "details unchecked".
- Never dismiss a place from one failed search. Retry with different phrasings and
  extended search, and check obvious domains by fetching the page. (Several "no own
  site" verdicts were wrong and were found easily by the owner.)

## 4. Research standard (before writing)

1. List every category and every area the content should cover. One source is never enough.
2. Use the place's own site first, then official and UK sources, then reputable press.
3. Check currency: dates, opening, seasons, closures. If it cannot be checked, leave it out.
4. Critique pass: what would the owner say is thin, missing or rushed? Fix first.
5. **Coverage by area.** After adding content, count entries per town (see
   `tools/coverage.py`). Thin towns are a defect, not an acceptable gap.

## 5. Headings and layout rules

- Headings are short: aim for 2 to 5 words, never over about 48 characters.
  "Exeter & East Devon", not "Stay in: Exeter, Exmouth and East Devon".
- Use the same area names everywhere: Torbay, South Devon, Exeter & East Devon,
  Dartmoor, North Devon & Exmoor, Plymouth & West Devon.
- Escape ampersands (`&amp;`) in headings.
- Order inside a page: by kind of trip or type first, then by area, then the
  area's towns together. Do not alternate types and areas.
- Each page has **one** "Jump to" line. If you add a hand-written one, give it the
  class `jumpman` so the automatic dropdown steps aside.
- Jump targets are ids on the heading `<div class="cat" id="...">`, not on a
  separate empty span, so the group opens when you land on it.
- Links must be real links in the HTML (plain `<a href>`), not built by script from
  heading names. A script that looks up headings by text breaks silently when a
  heading is renamed.
- Words like "every listing is free" read as free entry. Avoid.
- Dated headings (events, "Coming up") belong to the daily refresh; leave them.

## 5b. All or nothing: no hand-picked lists

The site does not choose for visitors. Do **not** create groups that are a hand-picked
subset ("picks", "best", "top", "favourites", a short list of hotels). Every place sits in
its town or area list, A to Z, and every filter is complete:

- "Find by type" and visitor ideas (couples, solo) are **search links**
  (`/?s=hostel&in=stay`), which search every listing, so they cannot be partial.
  The search reads the words in the entries, so say plainly in an entry what the place
  is (hostel, adults only, boutique, glamping, self-catering).
- Do not list letting agencies or chains as a sample. Either list all of a kind or none.
- If a new place belongs in a type, it needs no extra step: it is found by search.

## 6. Home page: one search

The home page has one search box (the big one under the title, `#hq`), which drives
the page search (`#q`, hidden on the home page, shown in the top bar on other pages).
Do not add a second visible search.

## 7. When you rename a heading

Search the whole repo for the old text (`grep -rn "Old heading" .`). Check the
jump lines, the By kind of trip links, any script that matches heading text, and the
other copy of the page (guide and home).

## Before a place is recorded as "no website of its own"

A place may only be given a map link and the "No website of its own that I could find" note after every step below has been tried and written down in the research notes. Stopping at a booking site or directory listing is not enough.

1. Search the name plus town, then the name plus village or postcode, then the name plus "website" and "book".
2. Guess the obvious domains (name.co.uk, name.com, thename-town.co.uk, name+town.co.uk) and open each one. Confirm any hit is the right business in the right place.
3. Open the business's Facebook page, Tripadvisor page, Booking.com page and Google Business listing, and look for a "Website" link or a domain in the About text.
4. For pubs, check the operator or brewery page (Punch, St Austell, Heavitree, Palmers and so on) and the CAMRA listing's website field.
5. For farms and campsites, check Pitchup, Campsites.co.uk and Hipcamp for an own-site link.
6. Check it is still open: a recent post, review or availability date, or a closure notice.

A site that blocks automated access or redirect-loops is marked "details unchecked", with the address given; it is not worked around. Anyone who supplies an address (for example the site owner) is taken at their word and the page is read.

## Booking sites count as proof a place is real

Many small places have no website of their own and take bookings through Booking.com, Pitchup, Holiday Cottages, Campsites.co.uk, Airbnb or similar. A place that is bookable there, or has recent dated reviews, is real and stays on the lists.

Having no website of its own is never a reason to remove or hold back a place. Only closure, sale, conversion, administration or having no accommodation offering at all is. Notes and summaries must not present "no own site" as a doubt about the place. Where the booking site is how guests book, say so in the entry ("Bookable through Pitchup").

## Settled rules: no going round in circles

- A place stays if it can be booked or is listed on a booking site, a tourist board site or search results. That counts as open. We do not question it further.
- A place is removed only on positive evidence it has closed, been sold, converted or gone into administration, with the evidence quoted.
- A research agent running out of time, stopping early or finding little is never a reason to remove or doubt a place. An unfinished check means "leave as it is".
- Extra detail (own website, description) is a bonus for later. It is never a condition of staying listed.

## Must-do rules: we are the place to find everything in Devon

These sit above every other rule on this page.

1. **Cover every angle.** The site exists to say where to go for everything in Devon: every place to stay, every place to eat and drink (takeaways included), every attraction. Gaps in coverage are our failures, not the user's problem.
2. **Keeping a place off the site needs a real reason.** The only real reasons are proof of closure, sale, administration or conversion, or proof that it offers nothing to visitors. A bad search, a thin result, a short research pass, a blocked website, a time-out or "I couldn't find much" are never reasons. If research was thin, the answer is to research again properly or list the place as it is, never to leave it out.
3. **Show live and current content.** Everything that can be booked or visited today is shown. Check what is open, keep entries up to date, and fix entries that are out of date.
4. **Show content accurately.** Say only what a source shows. Where details are not known, say "not stated" or link to a map. Never guess, and never present something unchecked as checked.
5. **Never look for reasons not to inform users.** If in doubt, include it, say what is and is not known, and flag it for a later proper check.

## We never phone anyone

Checks are done from websites, booking sites, tourist board listings and search results only. We do not suggest, plan or ask for phone calls to businesses. If a place cannot be checked from readable sources it stays listed as it is, with "not stated" where details are unknown.
