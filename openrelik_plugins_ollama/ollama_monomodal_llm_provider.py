from openrelik_plugins.interfaces import LLMProvider
from ollama import Client


class OllamaMonomodalLLMProvider(LLMProvider):
    """An LLM provider implementation for Ollama."""

    def configure(self, settings: dict[str, str]):
        self.server_url = settings['server_url']
        self.model_name = settings['model_name']
        self.encoding_format = settings.get('encoding_format', 'utf-8')
        self.encoding_errors = settings.get('encoding_errors', 'strict')

    def generate(self, prompt: str, files: list[bytes]) -> str:
        client = Client(host=self.server_url)
        for f in files or list():
            text = f.decode(encoding=self.encoding_format,
                            errors=self.encoding_errors)
            prompt = f"{prompt}\n\n<FILE>\n{text}\n<\\FILE>"
        response = client.chat(
            model=self.model_name,
            messages=[{'role': 'user', 'content': prompt}]
        )
        return response['message']['content']
