# vLLM LLaVA OneVision 1.5 Plugin

This package registers LLaVA OneVision 1.5 architecture names with vLLM via the
`vllm.general_plugins` entry point, using the custom implementation shipped in
this plugin.

## Install (editable)
```bash
git clone git@github.com:yuh-zha/llava_onevision_1_5_vllm_plugin.git
cd llava_onevision_1_5_vllm_plugin
pip install -e patch/vllm_plugin
```

## Enable

By default, vLLM loads all installed general plugins. To restrict loading to
this plugin only, set:

```bash
export VLLM_PLUGINS=llava_onevision1_5
```

## Trust Remote Code

The HuggingFace Transformers release does not yet include the
`llava_onevision1_5` config module. Load the model with
`--trust-remote-code` (or the equivalent vLLM config flag) so the config and
processor classes are fetched from the model repo.

## Acknowledgements
The implementation of the LLaVA OneVision 1.5 architecture is based on one [pull request](https://github.com/killTheHostage/vllm/blob/71f77283bff91242927eb259728872fcc3562353/vllm/model_executor/models/llava_onevison1_5.py) to the vllm project, with bugs fixed.
