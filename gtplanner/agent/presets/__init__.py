# coding:utf-8
from typing import Dict, List, Optional

from .rag_doc_qa import RAG_DOC_QA_PROMPT


DEFAULT_PRESET_DESCRIPTION = "General-purpose planner with no preset-specific constraints"


_PRESET_REGISTRY: Dict[str, Dict[str, str]] = {
    "rag-doc-qa": {
        "name": "rag-doc-qa",
        "prompt": RAG_DOC_QA_PROMPT,
        "description": "Document QA / standard-compliance RAG playbook",
    },
}


def available_presets(include_default: bool = True) -> Dict[str, str]:
    """Return available preset names mapped to short descriptions."""
    presets: Dict[str, str] = {}

    if include_default:
        presets["default"] = DEFAULT_PRESET_DESCRIPTION

    for name, meta in _PRESET_REGISTRY.items():
        presets[name] = meta["description"]

    return presets


def get_preset_catalog(include_default: bool = True) -> List[Dict[str, Optional[str]]]:
    """Return preset metadata entries suitable for CLI display."""
    catalog: List[Dict[str, Optional[str]]] = []

    if include_default:
        catalog.append({
            "name": "default",
            "description": DEFAULT_PRESET_DESCRIPTION,
            "prompt": None,
        })

    for meta in _PRESET_REGISTRY.values():
        catalog.append({
            "name": meta["name"],
            "description": meta["description"],
            "prompt": meta["prompt"],
        })

    return catalog


def get_preset_prompt(preset: Optional[str], language: Optional[str] = None) -> Optional[str]:
    """
    Resolve a preset prompt by name.

    Args:
        preset: Preset key from CLI or API.
        language: Currently unused, reserved for future localized presets.

    Returns:
        Preset prompt text or None when not found / default.
    """
    if not preset or preset == "default":
        return None

    meta = _PRESET_REGISTRY.get(preset)
    if not meta:
        return None

    return meta["prompt"]

