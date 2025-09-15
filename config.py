import os

class DefaultConfig:
    PORT = 3978
    APP_ID = os.environ.get("MicrosoftAppId", "")
    APP_PASSWORD = os.environ.get("MicrosoftAppPassword", "")

    # Azure AI Service credentials
    AI_SERVICE_ENDPOINT = os.environ.get("MicrosoftAIServiceEndpoint", "")
    AI_SERVICE_KEY = os.environ.get("MicrosoftAPIKey", "")