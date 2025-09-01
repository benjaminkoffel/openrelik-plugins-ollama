# OpenRelik Plugins for Ollama

This package provides two LLM Provider plugins for OpenRelik that integrate with Ollama.

## OllamaMonomodalLLMProvider

The monomodal provider assumes that all content is text. If files contents are provided along with a prompt, they will be decoded using either the default encoding or that configured in settings and then concatenated to the prompt. Each file will be encased within a marker currently, this is `<FILE>...</FILE>`.

## OllamaMultimodalLLMProvider

This prompt assumes the model is capable of processing multimodal data. The prompt will be supplied to the provider along with the unmodified contents of the provided files. If the configured model does not support the file type of any of the file contents passed in then it is likely to fail out.
