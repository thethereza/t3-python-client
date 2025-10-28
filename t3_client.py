"""
T3 Chat Client - Python Implementation

A Python client for interacting with t3.chat API, providing access to 50+ AI models
including Claude, GPT-4, Gemini, DeepSeek, and more through a single subscription.

This is a derivative work of t3router (https://github.com/vibheksoni/t3router)
Original work by vibheksoni, Python port with additional features.

License: MIT
"""

import os
import sys
import json
import uuid
import base64
import io
from typing import Optional, List, Dict, Any, Union
from pathlib import Path
from enum import Enum
from dataclasses import dataclass, field
import requests


class MessageType(Enum):
    """Message role type"""
    USER = "user"
    ASSISTANT = "assistant"


class ReasoningEffort(Enum):
    """Reasoning effort level for AI models"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Config:
    """Configuration for T3 chat requests"""
    include_search: bool = False
    reasoning_effort: ReasoningEffort = ReasoningEffort.LOW


@dataclass
class ContentType:
    """Base class for content types"""
    pass


@dataclass
class TextContent(ContentType):
    """Text content type"""
    text: str


@dataclass
class ImageContent(ContentType):
    """Image content type"""
    url: str
    base64: Optional[str] = None


@dataclass
class Message:
    """Represents a chat message"""
    role: MessageType
    content: str
    content_type: ContentType
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    @classmethod
    def new_text(cls, role: MessageType, content: str) -> 'Message':
        """Create a new text message"""
        return cls(
            role=role,
            content=content,
            content_type=TextContent(text=content)
        )

    @classmethod
    def new_image(cls, role: MessageType, url: str, base64_data: Optional[str] = None) -> 'Message':
        """Create a new image message"""
        return cls(
            role=role,
            content=url,
            content_type=ImageContent(url=url, base64=base64_data)
        )


class T3Client:
    """
    Client for interacting with t3.chat API

    Provides access to 50+ AI models through a single t3.chat subscription.

    Example usage:
        ```python
        from t3_client import T3Client

        # Initialize client
        client = T3Client.from_env()
        client.init()

        # Send a query
        response = client.query("What is the weather like?")
        print(response)

        # Send a query with an image
        response = client.query(
            "What's in this image?",
            image_path="photo.png"
        )
        print(response)
        ```
    """

    def __init__(self, cookies: str = None, convex_session_id: str = None):
        """
        Initialize T3 client

        Args:
            cookies: Browser cookies string from t3.chat (optional, can be set later)
            convex_session_id: Session ID from t3.chat (optional, can be set later)
        """
        self.cookies = cookies
        self.convex_session_id = None
        if convex_session_id:
            self.set_session_id(convex_session_id)

        self.thread_id: Optional[str] = None
        self.messages: List[Message] = []
        self.default_model: str = "claude-3.7"

        # Setup session with headers
        self.session = requests.Session()
        self._setup_headers()

    def _setup_headers(self):
        """Setup default headers for requests"""
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'accept-language': 'en-US,en;q=0.9',
            'cache-control': 'no-cache',
            'origin': 'https://t3.chat',
            'pragma': 'no-cache',
            'sec-fetch-dest': 'empty',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
        })

    def set_cookies(self, cookies: str):
        """Set the cookies for t3.chat authentication"""
        self.cookies = cookies

    def set_session_id(self, convex_session_id: str):
        """Set the convex session ID for t3.chat"""
        if not convex_session_id.startswith('"'):
            convex_session_id = f'"{convex_session_id}"'
        self.convex_session_id = convex_session_id

    def set_model(self, model: str):
        """Set the default model to use for queries"""
        self.default_model = model

    def set_credentials(self, cookies: str, convex_session_id: str):
        """Set both cookies and session ID in one call"""
        self.set_cookies(cookies)
        self.set_session_id(convex_session_id)

    def init(self) -> bool:
        """Initialize the client by sending a GET request to the main page"""
        try:
            response = self.session.get(
                'https://t3.chat/',
                headers={'Cookie': self.cookies}
            )
            return response.status_code == 200
        except Exception:
            return False

    def _encode_image(self, image_path: Union[str, Path]) -> str:
        """Encode an image file to base64"""
        with open(image_path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')

    def _parse_response(self, response_text: str) -> tuple[str, Optional[str]]:
        """Parse the response string and extract content (text or image)"""
        text_result = []
        image_url = None

        for line in response_text.split('\n'):
            line = line.strip()

            # Handle Server-Sent Events format
            if line.startswith('data: '):
                json_str = line[6:]  # Remove "data: " prefix

                if json_str == '[DONE]':
                    break

                try:
                    data = json.loads(json_str)

                    # Handle text deltas (streaming response)
                    if data.get('type') == 'text-delta':
                        delta = data.get('delta', '')
                        text_result.append(delta)

                    # Handle image generation
                    elif data.get('type') == 'image-gen':
                        image_url = data.get('url') or data.get('content')

                except json.JSONDecodeError:
                    pass

        return ''.join(text_result).strip(), image_url

    def new_conversation(self):
        """Start a new conversation by resetting thread ID and clearing messages"""
        self.thread_id = None
        self.messages.clear()

    def append_message(self, message: Message):
        """Append a message to the conversation without sending it"""
        self.messages.append(message)

    def get_messages(self) -> List[Message]:
        """Get all messages in the current conversation"""
        return self.messages

    def clear_messages(self):
        """Clear all messages in the current conversation"""
        self.messages.clear()

    def get_thread_id(self) -> Optional[str]:
        """Get the current thread ID"""
        return self.thread_id

    def download_image(self, url: str, save_path: Optional[Union[str, Path]] = None) -> str:
        """Download an image from a URL and optionally save it"""
        response = self.session.get(url)
        response.raise_for_status()

        if save_path:
            save_path = Path(save_path)
            save_path.parent.mkdir(parents=True, exist_ok=True)
            save_path.write_bytes(response.content)

        return base64.b64encode(response.content).decode('utf-8')

    def send(
        self,
        model: str,
        new_message: Optional[Message] = None,
        config: Optional[Config] = None,
        image_attachments: Optional[List[Dict[str, Any]]] = None
    ) -> Message:
        """Send the conversation messages to the chat API"""
        if config is None:
            config = Config()

        if new_message:
            self.messages.append(new_message)

        if not self.messages:
            return Message.new_text(MessageType.ASSISTANT, "Error: No messages to send")

        # Generate or use existing thread ID
        if self.thread_id is None:
            self.thread_id = str(uuid.uuid4())

        # Build messages JSON
        messages_json = []
        for i, msg in enumerate(self.messages):
            # Add attachments to the last message if provided
            attachments = []
            if i == len(self.messages) - 1 and image_attachments:
                attachments = image_attachments

            messages_json.append({
                'id': msg.id,
                'parts': [{
                    'type': 'text',
                    'text': msg.content
                }],
                'role': msg.role.value,
                'attachments': attachments
            })

        # Build request body
        body = {
            'messages': messages_json,
            'threadMetadata': {'id': self.thread_id},
            'responseMessageId': str(uuid.uuid4()),
            'model': model,
            'convexSessionId': self.convex_session_id,
            'modelParams': {
                'reasoningEffort': config.reasoning_effort.value,
                'includeSearch': config.include_search
            },
            'preferences': {
                'name': '',
                'occupation': '',
                'selectedTraits': [],
                'additionalInfo': ''
            },
            'userInfo': {'timezone': 'America/New_York'}
        }

        # Send request
        response = self.session.post(
            'https://t3.chat/api/chat',
            headers={
                'Cookie': self.cookies,
                'Content-Type': 'application/json',
                'Referer': f'https://t3.chat/chat/{self.thread_id}'
            },
            json=body
        )

        # Parse response
        parsed_text, image_url = self._parse_response(response.text)

        # Create assistant message
        if image_url:
            assistant_message = Message.new_image(MessageType.ASSISTANT, image_url)
        else:
            assistant_message = Message.new_text(MessageType.ASSISTANT, parsed_text)

        self.messages.append(assistant_message)
        return assistant_message

    def query(
        self,
        prompt: str,
        model: Optional[str] = None,
        image_path: Optional[Union[str, Path]] = None,
        config: Optional[Config] = None,
        new_conversation: bool = False
    ) -> str:
        """
        Send a query to the AI model with optional image attachment

        Args:
            prompt: The text prompt to send
            model: The model to use (defaults to self.default_model)
            image_path: Optional path to an image file to attach
            config: Optional configuration for the request
            new_conversation: Whether to start a new conversation

        Returns:
            String response from the AI

        Example:
            ```python
            # Simple text query
            response = client.query("What is 2+2?")

            # Query with image
            response = client.query(
                "What's in this image?",
                image_path="photo.png"
            )

            # Use different model with custom config
            response = client.query(
                "Complex question",
                model="gpt-4o",
                config=Config(reasoning_effort=ReasoningEffort.HIGH),
                new_conversation=True
            )
            ```
        """
        # Validate credentials
        if not self.cookies or not self.convex_session_id:
            raise ValueError("Credentials not set. Call set_credentials() first.")

        if new_conversation:
            self.new_conversation()

        if config is None:
            config = Config()

        if model is None:
            model = self.default_model

        # Create the message
        message = Message.new_text(MessageType.USER, prompt)

        # Handle image attachment if provided
        image_attachments = None
        if image_path:
            image_path = Path(image_path)
            if not image_path.exists():
                raise FileNotFoundError(f"Image file not found: {image_path}")

            # Read and encode image
            image_b64 = self._encode_image(image_path)

            # Determine MIME type
            mime_types = {
                '.png': 'image/png',
                '.jpg': 'image/jpeg',
                '.jpeg': 'image/jpeg',
                '.gif': 'image/gif',
                '.webp': 'image/webp'
            }
            mime_type = mime_types.get(image_path.suffix.lower(), 'image/png')

            # Create attachment structure
            image_attachments = [{
                'type': 'image',
                'id': str(uuid.uuid4()),
                'name': image_path.name,
                'mimeType': mime_type,
                'data': f'data:{mime_type};base64,{image_b64}'
            }]

        # Send the message
        response = self.send(model, message, config, image_attachments)

        # Return text content
        if isinstance(response.content_type, TextContent):
            return response.content_type.text
        elif isinstance(response.content_type, ImageContent):
            return f"[Image generated: {response.content_type.url}]"
        else:
            return response.content

    @classmethod
    def from_env(cls) -> 'T3Client':
        """
        Create a T3Client from environment variables

        Expects:
            T3_COOKIES: Browser cookies from t3.chat
            T3_SESSION_ID: Session ID from t3.chat

        Returns:
            Initialized T3Client instance
        """
        cookies = os.getenv('T3_COOKIES')
        session_id = os.getenv('T3_SESSION_ID')

        if not cookies or not session_id:
            raise ValueError("T3_COOKIES and T3_SESSION_ID environment variables must be set")

        return cls(cookies, session_id)
