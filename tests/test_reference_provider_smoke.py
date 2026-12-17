"""Opt-in provider interoperability. Only the pinned package install needs network."""

import asyncio
import hashlib
import json
import socket
import subprocess
from contextlib import asynccontextmanager
from pathlib import Path

import pytest
from test_reference_interop import PAPER, PMID
from test_reference_mcp_local_import import ROOT, _tool_text, open_mcp_session

pytestmark = [pytest.mark.integration, pytest.mark.slow, pytest.mark.smoke]

# Exercise the installed Keeper mapper and MCP read handler in their own environment.
# The local library double has no write operations or live Zotero connection.
KEEPER = """
import asyncio
import json
from importlib.metadata import version
from pathlib import Path
from mcp.server import MCPServer
from zotero_mcp.infrastructure.mappers.pubmed_mapper import map_pubmed_to_zotero
from zotero_mcp.infrastructure.mcp.basic_read_tools import register_basic_read_tools

class Library:
    async def get_item_snapshot(self, key):
        paper = json.loads(Path("paper.json").read_text(encoding="utf-8"))
        return {"key": key, "version": 3, "data": map_pubmed_to_zotero(paper)}, "synthetic"

server = MCPServer("interop")
register_basic_read_tools(server, Library())
result = asyncio.run(server.call_tool("get_item", {"key": "ABCD1234"}))
assert not result.is_error
data = result.structured_content or json.loads(result.content[0].text)
print(json.dumps([version("zotero-keeper"), data]))
"""


def keeper_item(workspace, lock):
    (workspace / "paper.json").write_text(json.dumps(PAPER), encoding="utf-8")
    package = lock["zotero-keeper"]
    result = subprocess.run(
        [
            "uv",
            "run",
            "--isolated",
            "--no-project",
            "--python",
            "3.12",
            "--with",
            f"zotero-keeper @ {package['package_source']}",
            "python",
            "-I",
            "-c",
            KEEPER,
        ],
        cwd=workspace,
        check=True,
        capture_output=True,
        text=True,
        timeout=300,
    )
    version, response = json.loads(result.stdout.splitlines()[-1])
    assert version == package["version"]
    return response


@asynccontextmanager
async def cached_pubmed(workspace: Path, lock):
    # Optional provider imports stay inside this opt-in smoke.
    import uvicorn
    from mcp.server.transport_security import TransportSecuritySettings
    from pubmed_search.presentation.mcp_server import http_cli
    from pubmed_search.presentation.mcp_server.http_security import LOCAL_HTTP_TENANT
    from starlette.applications import Starlette

    provider = lock["pubmed-search"]
    checkout = ROOT / provider["path"]
    assert Path(http_cli.__file__).resolve().is_relative_to(checkout.resolve())
    assert (
        subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()
        == provider["commit"]
    )
    guard = http_cli.AuxiliaryApiGuard(
        verifier=None, registry=http_cli.SessionManagerRegistry(None), mode="local"
    )
    cache = guard.session_manager_for(LOCAL_HTTP_TENANT)
    cache.warm_article_cache([dict(PAPER)])
    app = Starlette()
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        host = f"127.0.0.1:{port}"
        http_cli._mount_auxiliary_routes(
            app,
            transport="streamable-http",
            port=port,
            data_dir=str(workspace),
            transport_security=TransportSecuritySettings(allowed_hosts=[host]),
            guard=guard,
            searcher=None,
        )
        server = uvicorn.Server(uvicorn.Config(app, port=port, log_level="error"))
        task = asyncio.create_task(server.serve(sockets=[sock]))
        try:
            async with asyncio.timeout(10):
                while not server.started:
                    if task.done():
                        task.result()
                        raise RuntimeError("PubMed test server exited before startup")
                    await asyncio.sleep(0.02)
            yield f"http://{host}", cache.get_cached_article(PMID)
        finally:
            server.should_exit = True
            await asyncio.wait_for(task, timeout=10)


@pytest.mark.asyncio
async def test_locked_providers_converge_over_compact_stdio(tmp_path, monkeypatch):
    lock = json.loads((ROOT / "mcp-integration-lock.json").read_text(encoding="utf-8"))[
        "integrations"
    ]
    item = keeper_item(tmp_path, lock)
    calls = [
        ("save_reference_mcp", {"pmid": PMID}),
        ("reference_action", {"action": "save_agent", "article": item}),
    ]
    async with cached_pubmed(tmp_path, lock) as (url, cached):
        monkeypatch.setenv("PUBMED_MCP_API_URL", url)
        monkeypatch.setenv("NO_PROXY", "127.0.0.1")
        for order, tasks in enumerate((calls, calls[::-1])):
            workspace = tmp_path / str(order)
            workspace.mkdir()
            async with open_mcp_session(workspace, surface="compact") as session:
                for name, arguments in tasks:
                    response = await session.call_tool(name, arguments)
                    assert not response.is_error
                    assert "Retracted Publication" in _tool_text(response)
            (path,) = workspace.glob("projects/*/references/*/metadata.json")
            meta = json.loads(path.read_text(encoding="utf-8"))
            assert meta["verified"] and meta["pmid"] == PMID
            assert meta["zotero_key"] == item["item"]["key"]
            assert meta["publication_types"] == PAPER["publication_types"]
            assert meta["pubmed_transport_payload"] == cached
            encoded = json.dumps(cached, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            assert meta["payload_hash"] == hashlib.sha256(encoded.encode()).hexdigest()
