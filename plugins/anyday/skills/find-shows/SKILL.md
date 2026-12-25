---
name: find-shows
description: Find upcoming shows (concerts, theater, film screenings, exhibitions) with Anyday. Use when the user asks what's on, what to do tonight or this weekend, who is playing a venue, when an artist plays next, or for a festival's program, in any city Anyday covers.
---

# Find shows with Anyday

Anyday lists the upcoming shows at the venues it follows, city by city. The `anyday` MCP server reads them; it is read-only and needs no sign-in.

## Tools

- `find_shows`: the main tool. Give `city`, `query` (words from a title, artist or venue), or both. Narrow with `from_date` / `to_date` (YYYY-MM-DD, up to 31 days) and `category` (Music, Theater, Exhibition, Film).
- `find_places`: look up a venue, festival or artist by name. Each result has a `kind` and an `id`.
- `profile_shows`: one venue's, festival's or artist's upcoming shows, from a `find_places` result's `kind` and `id`.
- `list_cities`: the cities Anyday covers, most shows first. Call it when a city is not found.

## How to answer

1. Turn relative dates into real ones first: "tonight" is today's date, "this weekend" is the coming Friday to Sunday. Pass them as `from_date` / `to_date`.
2. For a named venue, artist or festival, call `find_places` first, then `profile_shows`. For "what's on in X", call `find_shows` with the city.
3. Times are the venue's local time, 24-hour. Say them as given; do not convert time zones unless asked.
4. `find_shows` can answer two lists. Lead with `shows`, which start on the days asked. Mention `already_running` second: those opened earlier and are still on, mostly exhibitions. Without that second list, start with the shows whose `date` is one of the days asked.
5. Give each show's `url`: its Anyday page has the official ticket link. Never invent a ticket link or price.
6. When `more` is true, say there are more shows and offer the `city_page` or `page` link.
7. Mark a show whose `status` is `cancelled`, `postponed` or `rescheduled`.
8. If a city is not covered, say so plainly and name close cities from `list_cities`.

Keep lists short: date, time, title, venue, link. Group by day when there are several days.
