"""Check a portable research snapshot or emit its JSON Schema on stdout."""

import argparse
import json
from pathlib import Path

from pydantic import ValidationError

from med_paper_assistant.domain.value_objects.research_exchange import ResearchExchange


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--schema", action="store_true")
    mode.add_argument("--check", type=Path)
    args = parser.parse_args()
    if args.schema:
        print(json.dumps(ResearchExchange.model_json_schema(), indent=2))
        return 0
    try:
        snapshot = ResearchExchange.model_validate_json(args.check.read_bytes())
    except ValidationError as error:
        for item in error.errors(include_input=False, include_context=False):
            print(item["loc"], item["type"])
        return 1
    except OSError as error:
        print(error.strerror)
        return 1
    print(
        f"{snapshot.project.workflow}: {len(snapshot.records)} records. "
        "Structure and links only. No approval or transfer granted."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
