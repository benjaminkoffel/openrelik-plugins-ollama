# OpenRelik Plugins for Ollama

This package provides two LLM Provider plugins for OpenRelik that integrate with Ollama.

## OllamaMonomodalLLMProvider

The monomodal provider assumes that all content is text. If files are provided along with the prompt that will be decoded using either the default encoding or that defined in settings and then concatenated to the prompt. Each file will be encapsulated with a marker currently, this is `<FILE>...</FILE>`.

## OllamaMultimodalLLMProvider

This prompt assumes the model is capable of processing multimodal data. The prompt will be supplied to the provider along with the unmodified contents of the provided files. If the configured model does not support the file type of any of the file contents passed in then it is likely to fail out.
