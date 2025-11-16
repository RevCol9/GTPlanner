"""Tests covering preset registry helpers without importing optional deps."""

from importlib import util
from pathlib import Path
from types import ModuleType
import sys


_PRESETS_MODULE: ModuleType | None = None


def _install_lightweight_package_stub(root: Path):
    """Install lightweight gtplanner package stubs for relative imports."""
    if "gtplanner" not in sys.modules:
        gtplanner_pkg = ModuleType("gtplanner")
        gtplanner_pkg.__path__ = [str(root / "gtplanner")]
        sys.modules["gtplanner"] = gtplanner_pkg

    if "gtplanner.agent" not in sys.modules:
        agent_pkg = ModuleType("gtplanner.agent")
        agent_pkg.__path__ = [str(root / "gtplanner" / "agent")]
        sys.modules["gtplanner.agent"] = agent_pkg


def _load_presets_module() -> ModuleType:
    global _PRESETS_MODULE
    if _PRESETS_MODULE is None:
        project_root = Path(__file__).resolve().parents[1]
        _install_lightweight_package_stub(project_root)
        module_path = project_root / "gtplanner" / "agent" / "presets" / "__init__.py"
        spec = util.spec_from_file_location(
            "gtplanner.agent.presets",
            module_path,
            submodule_search_locations=[str(module_path.parent)],
        )
        assert spec and spec.loader
        module = util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        _PRESETS_MODULE = module
    return _PRESETS_MODULE


def test_available_presets_includes_default_and_rag_doc_qa():
    presets_module = _load_presets_module()
    presets = presets_module.available_presets()

    assert "default" in presets, "Default preset should be listed for CLI choices"
    assert "rag-doc-qa" in presets, "RAG preset should remain available"
    assert presets["default"]


def test_catalog_contains_ordered_entries():
    presets_module = _load_presets_module()
    catalog = presets_module.get_preset_catalog()

    assert catalog[0]["name"] == "default"
    names = [entry["name"] for entry in catalog]
    assert "rag-doc-qa" in names
