# Reference Scripts

Optional tools for the kit's templates. The templates and [contracts](../contracts/README.md)
are normative; everything here can be done by hand or by another tool. See
[ADR-0001](../docs/adr/0001-allow-reference-scripts.md).

Scripts are grouped by language as in [github/spec-kit](https://github.com/github/spec-kit);
so far there is only `python/`. Requires [uv](https://docs.astral.sh/uv/).

The examples assume the kit is vendored as `.pm-spec` and run from the root of the adopting
repository; `--root` is the project's `artifact_directory`.

## Sources and correspondence

| Script | Job |
| ------ | --- |
| `correspondence_sync.py` | Takes over new `.msg` / `.eml` messages and converts them to Markdown |
| `source_register.py` | Issues codes, generates both views, checks references |

```bash
# once per project
uv run .pm-spec/scripts/python/source_register.py --root <dir> init

# whenever messages or documents arrive
uv run .pm-spec/scripts/python/correspondence_sync.py --root <dir> --from <exported-mail>
uv run .pm-spec/scripts/python/source_register.py --root <dir> sync

# before handing work over
uv run .pm-spec/scripts/python/correspondence_sync.py --root <dir> --check
uv run .pm-spec/scripts/python/source_register.py --root <dir> check
```

`--from` is a folder of exported messages; it is only read. The script does not connect to
a mailbox. Without `--from` it converts the messages already in `correspondence/`.

Set `settings` in `sources/sources.json` before the first `sync`, above all `restricted`,
`ownDomains`, and `types`: codes issued under wrong settings cannot be taken back.

Messages sent inside one Exchange organisation may carry only the sender's name, no address.
`ownDomains` cannot recognise them, so list your people in `ownPeople` too.

Other commands of `source_register.py`: `list`, `show`, `add`, `set`, `views`. Use `--help`.

## Methodology rules

`instruction_registry.py` issues identifiers of methodology rules (`MI-XNNN`) and their tests,
and checks that the registry, the methodologies, and citations agree. `--root` is the root of
the repository, not of a project.

```bash
uv run .pm-spec/scripts/python/instruction_registry.py init docs/contributing/<METHODOLOGY>.md
uv run .pm-spec/scripts/python/instruction_registry.py add --section "<Heading>" --statement "<Rule>"
# write the identifier into the methodology, then
uv run .pm-spec/scripts/python/instruction_registry.py sync
uv run .pm-spec/scripts/python/instruction_registry.py check <review.md>
```

Other commands: `show`, `list` (with `--untested`), `retire`.

## Tests

From the root of the kit:

```bash
uv run pytest
```
