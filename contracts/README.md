# Contracts

Data contracts of the kit: JSON Schemas (draft 2020-12) of the files that agents, scripts,
and `portunix specpm` exchange. A template says what a record means and which rules apply;
its contract fixes the exact structure, so different tools can work on the same file.

"Contract" here means a data format. A commercial contract with a customer is the
`source_authority` of a [Project Charter](../templates/project/charter.md).

| Contract | Describes | Template | Reference script |
| -------- | --------- | -------- | ---------------- |
| [source-register](source-register.schema.json) | Source register, `sources/sources.json` | [Source register](../templates/sources/source-register.md) | `scripts/python/source_register.py` |
| [correspondence-message](correspondence-message.schema.json) | Front matter of an e-mail converted to Markdown | [Source register](../templates/sources/source-register.md#correspondence) | `scripts/python/correspondence_sync.py` |
| [instruction-registry](instruction-registry.schema.json) | Identifiers of methodology rules, `MI-REGISTRY.json` | [Instruction registry](../templates/methodology/instruction-registry.md) | `scripts/python/instruction_registry.py` |
| [bok-module](bok-module.schema.json) | Manifest of a module of the body of knowledge, `body-of-knowledge/<type directory>/<id>/manifest.json` | [Body of knowledge](../body-of-knowledge/README.md#manifest) | — (kit data, checked by `tests/test_body_of_knowledge.py`) |
| [project-profile](project-profile.schema.json) | Manifest of a project profile, `project-profiles/<id>/manifest.json` | [Project profiles](../project-profiles/README.md#manifestjson) | — (kit data, checked by `tests/test_body_of_knowledge.py`) |
| [project-profile-lifecycle](project-profile-lifecycle.schema.json) | Phases and gates of a project profile, `project-profiles/<id>/lifecycle.json` | [Project profiles](../project-profiles/README.md#lifecyclejson) | — (kit data, checked by `tests/test_body_of_knowledge.py`) |

## Rules

1. A contract is normative for structure, the template for meaning. A script that disagrees
   with either is wrong.
2. One contract per file, named `<artifact>.schema.json`.
3. A new optional field is a compatible change. Removing or renaming a field, or making one
   required, needs a new major version of the contract.
4. Contracts hold nothing specific to one organisation. What differs between adopters is
   a setting in the data file.
5. Every contract is covered by a test that validates real output of its reference script, or
   the kit's own data files when the contract has no script.
