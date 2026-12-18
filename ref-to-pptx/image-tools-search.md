# Image Search — Parameters, Batch, Ranking, and Provenance Detail

Detail for [`image.md`](./vendor/ppt-master/scripts/docs/image.md)
§ `image_search.py`: the full parameter table, batch runner and ranking,
`image_sources.json` format, failure handling, and candidate-paging/output
detail. Providers, query guidance, and the license filter live in the main
document.

## Parameters

| Parameter | Default | Description |
|---|---|---|
| `query` (positional, required) | — | Simplified internally |
| `--query-variant` | — | Repeatable alias/translation; batch rows use `query_variants` |
| `--filename` (required) | — | Output filename matching the resource list |
| `-o / --output` | `.` | Output directory; manifest defaults to `<output>/image_sources.json` |
| `--slide`, `--purpose`, `--orientation` | `""`, `""`, `any` | Recorded slide id; `background` / `hero` / `side` / `accent`; `landscape` / `portrait` / `square` |
| `--min-width / --min-height` | `1200 / 800` | Downloaded-pixel floors; `--from-url` honors explicit lower overrides |
| `--provider` | chain | Pin one provider |
| `--strict-no-attribution` | off | Refuse CC BY / CC BY-SA |
| `--require-terms` | — | Repeatable identity gate; comma separates groups, `A|B` aliases |
| `--save-candidates` | off | Thumbnail mode: one ranked page of previews plus `review_sheet.jpg`, no original |
| `--max-candidates` | `8` | Page size; `0` = complete pool, debugging only |
| `--candidate-page` | `1` | Ranked page; page 2 starts at rank 9. Single-query continuation inherits the saved pool request; batch reruns every `Needs-Selection` row at that page |
| `--promote <candidate>` | — | Download exactly one selected original, enforce gates, write provenance |
| `--from-url <url>` | — | Manual replacement recorded as `license_tier: manual`; works without vision |
| `--manifest <path>` | `images/image_queries.json` | Override the manifest path |

## Batch runner

Required per item: `filename`, `query`, `status`; optional: `query_variants`,
`candidate_page`, `slide`, `purpose`, `orientation`, `provider`,
`strict_no_attribution`, `min_width`, `min_height`, `required_terms`. The
runner revalidates every `Sourced` row against its file, dimensions, and
manifest entry (drift → `Failed`), then searches all `Pending` / `Failed`
rows concurrently (default concurrency 3, `--concurrency N` or
`IMAGE_SEARCH_CONCURRENCY`; `1` for strict pacing on rate-sensitive free
providers). Thumbnail mode writes `Needs-Selection` with `candidate_page`,
`candidate_count`, `candidate_total`, `has_more_candidates`,
`next_candidate_page`, and the `review_sheet` path, creating no image or
provenance; to see the next page for one row set its `candidate_page` to
`next_candidate_page`, reset only that row to `Pending`, and rerun;
`--candidate-page N` on the batch run advances every `Needs-Selection` row at
once. A positional query is rejected in batch mode rather than ignored.
Promoting with the same `--batch` manifest moves the row to `Sourced`.
Provider failures stay retryable `Failed`; clean exhaustion becomes
`Needs-Manual`; status is saved after each completion.

## Ranking

Ranking orders provider metadata, never pixels, and must not be tuned into a
taste engine: hard-reject invalid licenses and zero relevance; in best-only
mode reject any candidate missing a `required_terms` group; in thumbnail mode
keep strict matches first and admit a near match only when exactly one group
is missing and the finding query still has strong relevance (marked
`identity_evidence: visual-verification-required`, never auto-promoted); then
metadata-verified identity in the title outranks a URL-only match; concrete
query tokens match whole ASCII tokens (`office` ≠ `officer`) and dominate
generic words; orientation is a small penalty, no-attribution a small bonus,
pixel count capped so a huge weak match cannot beat a smaller accurate one.

## `image_sources.json` format

Each successful download appends or replaces one entry keyed on `filename`;
the file is written atomically and is idempotent, and an unreadable existing
manifest blocks the write.

```json
{
  "license_verification": "provider metadata used; manual review recommended for external delivery",
  "generated_at": "2026-05-01T12:17:59.856275Z",
  "items": [ {
    "filename": "team.jpg", "slide": "03_team", "purpose": "Leadership photo",
    "search_query": "executive boardroom meeting", "matched_query": "leadership team boardroom",
    "selection_method": "metadata-ranked", "orientation": "landscape",
    "provider": "openverse", "stage": "all",
    "title": "Untitled", "author": "",
    "source_page_url": "https://www.rawpixel.com/...", "download_url": "https://...",
    "license_name": "CC0", "license_url": "https://creativecommons.org/publicdomain/zero/1.0/",
    "license_tier": "no-attribution", "attribution_required": false,
    "width": 1024, "height": 683,
    "metadata_dimensions": { "width": 4800, "height": 3200, "note": "upstream-reported size; actual downloaded file is smaller (likely a preview)" },
    "attribution_text": "team.jpg — \"Untitled\" via Openverse — license: CC0 (...)",
    "status": "sourced"
  } ]
}
```

`matched_query` is the query or variant that found the asset;
`selection_method` is `visual-thumbnail` after a reviewed promotion or
`metadata-ranked` for the strict path; `width` / `height` are measured from
the saved file (use them for layout) while `metadata_dimensions` appears only
when the upstream claim differs; `license_tier` drives Executor's attribution;
`attribution_text` is the canonical credit source, compressed only through
[`image-searcher.md`](./vendor/ppt-master/references/image-searcher.md) §7's
grammar; `stage` is `all` or `no-attribution-only`.

## Failure handling

Extends [`image-base.md`](./vendor/ppt-master/references/image-base.md) §3. No
candidates from any provider or stage → `Needs-Manual` (suggest a more precise
query or another provider; rerun without `--strict-no-attribution` only when
the page may carry credit). No acceptable image on the current page with
`has_more_candidates` → fetch `next_candidate_page` without changing the query
or downloading. A page past `candidate_total` → pool exhausted, add a variant
or move to the manual boundary. Some previews fail while another qualifies →
keep the set. Every preview fails, or a provider/network failure remains →
`Failed`, retried by a later batch. A promoted original fails its
download/readability/dimension gate → stay `Needs-Selection` and select
another or change the query. A best-only download 403/404 → the dispatcher
falls to the next ranked candidate. A keyed provider without a key → skipped.
CLI exit: a prepared `Needs-Selection` set returns `0`; `Failed` or
`Needs-Manual` returns `1`.

## Candidate paging and output detail

- A downloaded camera multi-picture JPEG (MPO, common among Commons
  originals) is rewritten as its primary frame before validation so every
  later consumer sees a single-frame JPEG. An original above Pillow's
  decompression-warning size (about 89.5 megapixels) is first reduced by the
  smallest power of two that fits, keeping format, EXIF, and ICC data, so
  later readers neither warn nor decode hundreds of megabytes.
- Standalone CLI use remains best-only unless `--save-candidates` is explicit.
- Paging on with `--candidate-page 2`: the pool's saved `required_terms`,
  `query_variants`, orientation, and minimum dimensions are inherited unless
  given again, and a changed query is refused as a page continuation (start a
  new page-1 pool instead). In batch mode `--candidate-page 2` reruns every
  `Needs-Selection` row at that page, or set one row's `candidate_page` to
  `next_candidate_page` and reset only it to `Pending`. Candidate numbering
  continues at 9, earlier pages stay in `candidates.json` (`saved_pages`) so
  any saved thumbnail remains promotable, and no original is downloaded. Only
  after the pool is exhausted materially change the identity wording,
  viewpoint, translation, alias, or disambiguator and generate a fresh pool.
- Output: `--save-candidates` writes thumbnail-only
  `candidates/<stem>/candidates.json`, at most 8 provider previews by default,
  and `review_sheet.jpg`, with no target image or provenance entry;
  `--candidate-page N` advances through the ranked pool while keeping earlier
  pages' entries in `candidates.json`; `--max-candidates 0` explicitly dumps
  all candidates for exceptional debugging. Best-only / `--promote` saves one
  original to the specified output directory (auto-converts webp → jpg via
  Pillow when the filename extension demands) and writes the
  `image_sources.json` provenance manifest, idempotent on `filename` and
  atomic; damaged existing provenance blocks replacement.
