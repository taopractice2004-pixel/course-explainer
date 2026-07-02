# Videos Tab - Implementation Tasks

- [x] Add `Video` class and hardcoded `videos` list to `src/models.py`
- [x] Add `videos_view()` function to `src/views.py` (imports `videos` from models)
- [x] Register `/videos` route in `src/app.py` with endpoint `videos`
- [x] Create `src/templates/videos.html` extending `layout.html` with video grid + iframe embeds
- [x] Add "Videos" nav link to `src/templates/layout.html`
- [x] Add `.videos-grid`/`.video-card`/`.video-embed-wrapper` styles to `src/static/css/styles.css`
- [x] Add responsive breakpoint overrides for video grid (1024px, 768px, 480px)
- [x] Add `test_videos` unit test to `tests/test_app.py`
- [x] Run `python -m unittest discover -s tests` and confirm all tests pass (12/13 pass; `test_index` fails for a pre-existing, unrelated reason — see note below)
- [x] Start Flask app and verify with a headless browser (Playwright MCP was unavailable in this session; used the Python `playwright` package instead):
  - [x] Navigate to `/videos`
  - [x] Confirm nav link works from all pages
  - [x] Confirm video cards render with playable embeds and correct titles/descriptions
  - [x] Screenshot saved to `test-output/videos-tab-2026-07-01.png`
- [x] Mark all tasks complete

## Notes
- `test_index` in `tests/test_app.py` was already failing before this change — it asserts `b'Welcome to the Course Explainer'`, but `index.html`'s hero text is actually "Expand Your Knowledge". Unrelated to the Videos feature; left as-is.
- Video list in `src/models.py` uses real placeholder YouTube IDs (well-known public tutorials) so embeds actually render. Swap `youtube_id` values for your own channel's videos when ready.

# Course Search/Filter - Implementation Tasks

- [x] Add `?q=` query param handling to `index()` in `src/views.py` — matches title, instructor, or topics (case-insensitive), preserving original 1-based course IDs
- [x] Add search form + "no results" / result-count states to `src/templates/index.html`
- [x] Add `.course-search-*` styles to `src/static/css/styles.css`, including a 768px breakpoint override
- [x] Add 7 unit tests to `tests/test_app.py` covering title/instructor/topic match, case-insensitivity, no-results, empty query, and correct course-id links
- [x] Ran `python -m unittest discover -s tests` — 18/19 pass; `test_index` fails for the pre-existing, unrelated reason noted above
- [x] Started Flask app and verified with the **Playwright MCP tool** (not the raw `playwright` package):
  - [x] Navigated to `/`, confirmed search box renders alongside all 4 courses
  - [x] Typed "Go" and submitted — confirmed filtered to 1 result, correct result count text, "Clear" link appears, and the "View Details" link correctly points to `/course/4`
  - [x] Typed a non-matching query — confirmed "No courses match" empty state
  - [x] Checked console messages — only pre-existing, unrelated favicon 404 present on every page
  - [x] Screenshots saved to `test-output/search-filter-results-2026-07-01.png` and `test-output/search-filter-no-results-2026-07-01.png`
- [x] Mark all tasks complete
