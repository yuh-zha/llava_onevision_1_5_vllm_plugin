"""vLLM plugin to register LLaVA OneVision 1.5 architectures."""

from __future__ import annotations

ARCHITECTURE_TO_CLASS = {
    "LLaVAOneVision1_5_ForConditionalGeneration": (
        "vllm_llava_onevision1_5_plugin.llava_onevision1_5:"
        "LlavaOnevision1_5_ForConditionalGeneration"
    ),
    "LlavaOnevision1_5ForConditionalGeneration": (
        "vllm_llava_onevision1_5_plugin.llava_onevision1_5:"
        "LlavaOnevision1_5_ForConditionalGeneration"
    ),
    "LlavaOnevision1_5_ForConditionalGeneration": (
        "vllm_llava_onevision1_5_plugin.llava_onevision1_5:"
        "LlavaOnevision1_5_ForConditionalGeneration"
    ),
}

_REGISTERED = False


def register() -> None:
    """Register LLaVA OneVision 1.5 architectures with vLLM."""
    global _REGISTERED
    if _REGISTERED:
        return
    _REGISTERED = True

    from vllm.model_executor.models.registry import ModelRegistry

    for arch, target in ARCHITECTURE_TO_CLASS.items():
        ModelRegistry.register_model(arch, target)
