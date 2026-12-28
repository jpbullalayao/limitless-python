# Changelog

## [Unreleased]

## [2.1.0] - 2026-12-28

### Added
- HTTP requests now go through a `RequestsClient` with a default timeout of 80 seconds, configurable via `limitless.default_http_client`.

## [2.0.0] - 2026-12-22

### Added
- API responses keep the HTTP status and headers on `last_response`.

### Changed
- List API calls return a `ListObject` with the results in `.data`. Integer indexing such as `Tournament.list()[0]` is no longer supported; use `.data[0]`.
- Standings, pairings, and deck rules are returned as `TournamentStanding`, `TournamentPairing`, and `DeckRule` objects instead of `Tournament` or `Game`.

### Fixed
- Failed API responses now raise typed exceptions instead of returning the error body as a successful result. Exception classes map to known Limitless API errors such as `Invalid Access Key`, `Invalid tournament ID`, `Tournament not found.`, and `Game not found.`
- Nested objects and lists in API responses are wrapped as `LimitlessObject`s, so fields such as `details.organizer.name` and `standing.record.wins` support attribute access.
- Missing attributes on a `LimitlessObject` raise `AttributeError`, so `hasattr` and `getattr(obj, "field", None)` work. Subscript access still raises `KeyError`.

## [1.1.0] - 2025-01-27

### Added
- Added pretty printing to `LimitlessObject` responses using JSON formatting with indentation and sorted keys.

## [1.0.1] - 2025-12-26

### Added
- Added `requests` as an install dependency in `setup.py`. The `requests` module will now be automatically installed when users install `limitless-python` via pip, uv, or other package managers.

### Changed
- Updated package description from "Limitless API" to "LimitlessTCG API" in both `README.md` and `setup.py` for better clarity.

### Fixed
- Fixed typo in `api_resource.py`.

## [1.0.0] - 2023-07-17

### Added
- Initial release of `limitless-python`
- Support for listing tournaments via `limitless.Tournament.list()`
- Support for retrieving tournament standings via `limitless.Tournament.get_standings(id="...")`
- Support for listing games via `limitless.Game.list()`

[2.1.0]: https://github.com/jpbullalayao/limitless-python/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/jpbullalayao/limitless-python/compare/v1.1.0...v2.0.0
[1.1.0]: https://github.com/jpbullalayao/limitless-python/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/jpbullalayao/limitless-python/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/jpbullalayao/limitless-python/releases/tag/v1.0.0

