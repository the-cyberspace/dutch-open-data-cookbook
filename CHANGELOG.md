# Changelog

## Unreleased

- BRO: fetch only the last 35 days through the object endpoint (period filter) instead of the complete CSV series, poll every 12 hours instead of 6.
- The checker now also runs the `command_line` examples.
- Example packages had an extra top-level name and only worked with `!include_dir_merge_named`; they now fit the documented `!include_dir_named` setup. CI's check_config now fails on a partial configuration instead of passing.
- First set of recipes: PDOK, Luchtmeetnet, KNMI, Rijkswaterstaat, CBS, RIVM Atlas Leefomgeving, BRO, NDW, water boards.
- Shared pitfalls page and a checker that runs every REST example against the live source.
