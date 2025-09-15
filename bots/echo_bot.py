# Copyright (c) Microsoft Corporation. All rights reserved.
# Licensed under the MIT License.

from botbuilder.core import ActivityHandler, TurnContext

class EchoBot(ActivityHandler):
    def __init__(self, text_analytics_client):
        super().__init__()
        self.text_analytics_client = text_analytics_client  # Azure AI client

    async def on_members_added_activity(self, members_added, turn_context: TurnContext):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity("Hello and welcome!")

    async def on_message_activity(self, turn_context: TurnContext):
        text = turn_context.activity.text

        # --- Azure AI Text Analytics: Sentiment Analysis ---
        try:
            response = self.text_analytics_client.analyze_sentiment([text])[0]
            sentiment = response.sentiment
            await turn_context.send_activity(f"🔍 Sentiment detected: {sentiment}")
        except Exception as e:
            await turn_context.send_activity(f"(Could not analyze sentiment: {str(e)})")

        # --- Traditional Bot Behavior ---
        if text.lower() in ["hi", "hello"]:
            await turn_context.send_activity("Hello! I’m your chatbot with AI sentiment analysis.")
        else:
            reversed_text = text[::-1] if text else ""
            await turn_context.send_activity(f"Reversed: {reversed_text}")
