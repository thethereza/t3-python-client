#!/usr/bin/env python3
"""
Example usage of the T3 Chat Client

Make sure to set T3_COOKIES and T3_SESSION_ID environment variables before running.
"""

from t3_python_client import T3Client, Config, ReasoningEffort


def basic_example():
    """Basic text query example"""
    print("=== Basic Query Example ===\n")

    # Initialize client from environment variables
    client = T3Client.from_env()

    # Initialize the client
    if client.init():
        print("✓ Client initialized successfully\n")

    # Send a simple query
    response = client.query("What is the capital of France?")
    print(f"User: What is the capital of France?")
    print(f"Assistant: {response}\n")


def conversation_example():
    """Multi-turn conversation example"""
    print("=== Conversation Example ===\n")

    client = T3Client.from_env()
    client.init()

    # First message
    response1 = client.query("Let's talk about Python programming", new_conversation=True)
    print(f"User: Let's talk about Python programming")
    print(f"Assistant: {response1}\n")

    # Continue the conversation (same thread)
    response2 = client.query("What are some best practices?")
    print(f"User: What are some best practices?")
    print(f"Assistant: {response2}\n")

    print(f"Total messages in conversation: {len(client.get_messages())}\n")


def different_models_example():
    """Using different AI models"""
    print("=== Different Models Example ===\n")

    client = T3Client.from_env()
    client.init()

    models = ["claude-3.7", "gpt-4o", "gemini-2.0-flash"]
    prompt = "What is 2+2? Answer with just the number."

    for model in models:
        try:
            response = client.query(prompt, model=model, new_conversation=True)
            print(f"Model: {model}")
            print(f"Response: {response}\n")
        except Exception as e:
            print(f"Model {model} failed: {e}\n")


def advanced_config_example():
    """Using advanced configuration"""
    print("=== Advanced Configuration Example ===\n")

    client = T3Client.from_env()
    client.init()

    # Create custom configuration
    config = Config(
        reasoning_effort=ReasoningEffort.HIGH,
        include_search=True
    )

    # Send a complex query with high reasoning effort
    response = client.query(
        "Explain quantum entanglement in simple terms",
        model="claude-3.7",
        config=config,
        new_conversation=True
    )
    print(f"User: Explain quantum entanglement in simple terms")
    print(f"Assistant: {response}\n")


def image_query_example():
    """Query with image attachment"""
    print("=== Image Query Example ===\n")

    client = T3Client.from_env()
    client.init()

    # Send a query with an image
    # Replace 'path/to/image.png' with an actual image path
    try:
        response = client.query(
            "What do you see in this image?",
            model="claude-3.7",
            image_path="path/to/image.png",
            new_conversation=True
        )
        print(f"User: What do you see in this image?")
        print(f"Assistant: {response}\n")
    except FileNotFoundError:
        print("Image file not found. Update the path in this example.\n")


if __name__ == "__main__":
    import sys

    try:
        # Run examples
        basic_example()
        print("-" * 60 + "\n")

        conversation_example()
        print("-" * 60 + "\n")

        different_models_example()
        print("-" * 60 + "\n")

        advanced_config_example()

        # Uncomment to try image example:
        # print("-" * 60 + "\n")
        # image_query_example()

    except ValueError as e:
        print(f"Error: {e}")
        print("\nMake sure to set environment variables:")
        print("  export T3_COOKIES='your_cookies_here'")
        print("  export T3_SESSION_ID='your_session_id_here'")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
