from openrelik_plugins.interfaces import LLMProvider
from ollama import Client


class OllamaMultimodalLLMProvider(LLMProvider):
    """An LLM provider implementation for Ollama."""

    def configure(self, settings: dict[str, str]):
        self.server_url = settings['server_url']
        self.model_name = settings['model_name']

    def generate(self, prompt: str, files: list[bytes]) -> str:
        client = Client(host=self.server_url)
        response = client.chat(
            model=self.model_name,
            messages=[
                {'role': 'user', 'content': prompt, 'images': files},
            ]
        )
        return response['message']['content']
