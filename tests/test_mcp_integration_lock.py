from __future__ import annotations

import configparser
import json
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.version import Version

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / "mcp-integration-lock.json"
SCRIPTS_DIR = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from migrate_mcp_json import REQUIRED_SERVERS  # noqa: E402


def _lock() -> dict:
    return json.loads(LOCK_PATH.read_text(encoding="utf-8"))


def _pyproject(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def test_lock_matrix_covers_every_managed_external_mcp_at_sdk2() -> None:
    lock = _lock()
    integrations = lock["integrations"]
    authority = json.loads((ROOT / "tool-surface-authority.json").read_text(encoding="utf-8"))

    assert lock["policy"] == {
        "python_mcp_sdk_major": 2,
        "allow_mcp_v1_fallback": False,
    }
    assert set(integrations) == {
        "asset-aware",
        "pubmed-search",
        "cgu",
        "drawio",
        "zotero-keeper",
    }

    for name, integration in integrations.items():
        assert integration["mcp_sdk_major"] == 2, name
        assert integration["mcp_requirement"].startswith("mcp>=2"), name
        assert integration["commit"].isalnum() and len(integration["commit"]) == 40, name
        archive = f"{integration['repository']}/archive/{integration['commit']}.tar.gz"
        if subdir := integration.get("package_subdirectory"):
            archive += f"#subdirectory={subdir}"
        assert integration["package_source"] == archive, name
        assert integration["entrypoint"], name
        assert integration["version"], name
        assert integration["surface"]["tools"] == authority["externalMcp"][name], name
        assert integration["surface"]["prompts"] >= 0, name
        assert integration["surface"]["resources"] >= 0, name
        assert integration["smoke_call"]["tool"], name
        assert isinstance(integration["smoke_call"]["arguments"], dict), name


def test_locked_submodule_commits_versions_and_requirements_match_checkout() -> None:
    integrations = _lock()["integrations"]
    modules = configparser.ConfigParser(interpolation=None)
    modules.read(ROOT / ".gitmodules", encoding="utf-8")
    urls = {
        section["path"]: section["url"].removesuffix(".git")
        for section in (modules[key] for key in modules.sections())
    }
    pinned = {
        entry["path"]: entry
        for entry in integrations.values()
        if entry["source_kind"] == "git-submodule"
    }
    assert urls == {path: entry["repository"] for path, entry in pinned.items()}
    index = subprocess.check_output(
        ["git", "ls-files", "--stage", "--", "integrations"], cwd=ROOT, text=True
    )
    gitlinks = {}
    for line in index.splitlines():
        if line.startswith("160000 "):
            _, commit, stage, path = line.split(maxsplit=3)
            assert stage == "0", path
            gitlinks[path] = commit
    assert gitlinks == {path: entry["commit"] for path, entry in pinned.items()}
    for package, source in _pyproject(ROOT / "pyproject.toml")["tool"]["uv"]["sources"].items():
        if source.get("path", "").startswith("integrations/"):
            assert pinned[source["path"]]["package"] == package

    for name, integration in integrations.items():
        if integration["source_kind"] != "git-submodule":
            continue
        checkout = ROOT / integration["path"]
        checked_out_commit = subprocess.run(
            ["git", "-C", str(checkout), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        ).stdout.strip()
        assert checked_out_commit == integration["commit"], name

        pyproject_path = checkout / integration.get("package_subdirectory", "") / "pyproject.toml"
        project = _pyproject(pyproject_path)["project"]
        assert project["name"] == integration["package"], name
        assert integration["entrypoint"] in project["scripts"], name
        assert project["version"] == integration["version"], name
        mcp_dependencies = [
            Requirement(dependency)
            for dependency in project["dependencies"]
            if Requirement(dependency).name == "mcp"
        ]
        assert len(mcp_dependencies) == 1, name
        specifier = mcp_dependencies[0].specifier
        assert Version("2.0.0") in specifier, name
        assert Version("1.99.99") not in specifier, name
        assert Version("3.0.0") not in specifier, name


def test_workspace_and_migration_use_the_same_safe_launch_contract() -> None:
    workspace = json.loads((ROOT / ".vscode/mcp.json").read_text(encoding="utf-8"))

    for name in ["pubmed-search", "cgu", "zotero-keeper", "asset-aware", "drawio"]:
        assert workspace["servers"][name] == REQUIRED_SERVERS[name], name

    zotero_args = workspace["servers"]["zotero-keeper"]["args"]
    zotero = _lock()["integrations"]["zotero-keeper"]
    assert zotero_args == [
        "--python",
        "3.12",
        "--from",
        zotero["package_source"],
        zotero["entrypoint"],
    ]
    assert zotero_args != ["zotero-keeper"]

    drawio = workspace["servers"]["drawio"]
    assert drawio["command"] == "uv"
    assert "drawio-mcp-server" in drawio["args"]
    assert "@drawio/mcp" not in drawio["args"]


def test_setup_and_vsix_sources_do_not_launch_known_mcp1_fallbacks() -> None:
    launcher_paths = [
        ROOT / "scripts/setup.sh",
        ROOT / "scripts/setup.ps1",
        ROOT / "scripts/setup-integrations.sh",
        ROOT / "scripts/setup-integrations.ps1",
        ROOT / "scripts/start-drawio.sh",
        ROOT / "scripts/start-drawio.ps1",
        ROOT / "vscode-extension/src/extension.ts",
    ]
    combined = "\n".join(path.read_text(encoding="utf-8") for path in launcher_paths)

    assert "@drawio/mcp" not in combined
    assert "buildMcpCommand(uvPath, 'zotero-keeper')" not in combined
    assert "buildMcpCommand(uvPath, 'pubmed-search-mcp')" not in combined
    assert "MCP_INTEGRATION_PACKAGES['zotero-keeper']" in combined
    assert "buildPinnedUvxCommand" in combined


def test_setup_summaries_list_all_managed_mcp_surfaces() -> None:
    expected = (
        "mdpaper 118/12, pubmed-search 41, CGU 11, asset-aware 30, drawio 23, zotero-keeper 50"
    )

    for relative_path in ("scripts/setup.sh", "scripts/setup.ps1"):
        assert expected in (ROOT / relative_path).read_text(encoding="utf-8")


def test_node_foam_lock_matches_vsix_foam_mcp_helper() -> None:
    foam = _lock()["node_integrations"]["foam"]
    source = (ROOT / "vscode-extension" / "src" / "foamMcp.ts").read_text(encoding="utf-8")

    assert foam["repository"] == "https://github.com/foambubble/foam"
    assert foam["package"] == "foam-cli"
    assert foam["mode"] == "read-only"
    assert foam["env"] == {"FOAM_TELEMETRY": "0"}
    assert f"repository: '{foam['repository']}'" in source
    assert f"package: '{foam['package']}'" in source
    assert f"version: '{foam['version']}'" in source
    assert "FOAM_TELEMETRY: '0'" in source
