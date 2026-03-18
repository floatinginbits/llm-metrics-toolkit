import json
import sys

def extract_messages(data):
    """
    Extract all messages from JSON.
    """
    messages = []

    # Input JSON should have following format. Each message object will
    # be a dictionary containing various attributes about the message
    #
    # [
    #   {
    #     "chat": {
    #       "messages": [
    #         message_1,
    #         message_2,
    #       ]
    #     }
    #   }
    # ]
    if isinstance(data, list):
        if data and isinstance(data[0], dict) and 'chat' in data[0]:
            chat_data = data[0]['chat']
            if isinstance(chat_data, dict) and 'messages' in chat_data:
                messages_list = chat_data['messages']
                for message in messages_list:
                    if isinstance(message, dict):
                        messages.append(message)

    return messages

def compute_conversation_cost(file_path):
    """
    Compute total cost from an OpenWebUI conversation JSON export.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: File '{file_path}' is not valid JSON.")
        sys.exit(1)

    # Extract messages from the JSON structure
    all_messages = extract_messages(data)

    if not all_messages:
        print("Error: No messages found in the JSON structure.")
        print("Please check the JSON format.")
        sys.exit(1)

    # Initialize totals
    total_cost = 0.0
    assistant_count = 0
    processed_count = 0

    print(f"Found {len(all_messages)} total messages in the file.")

    # Iterate through all extracted messages
    for message in all_messages:
        processed_count += 1

        # Check if it's an assistant message
        if message.get("role") == "assistant":
            assistant_count += 1

            # Get the cost from usage if it exists
            usage = message.get("usage", {})
            cost = usage.get("cost", 0.0)

            # Ensure cost is a number
            if isinstance(cost, (int, float)):
                total_cost += cost
            else:
                print(f"Warning: Non-numeric cost in message {message.get('id', 'unknown')}")

    # Print results
    print(f"\nAnalysis Results:")
    print(f"Total messages processed: {processed_count}")
    print(f"Assistant messages found: {assistant_count}")
    print(f"Total conversation cost: ${total_cost:.8f}")

    return total_cost

if __name__ == "__main__":
    # Check for command line argument
    if len(sys.argv) != 2:
        print("Usage: python compute_cost.py <conversation_json_file>")
        print("Example: python compute_cost.py conversation.json")
        sys.exit(1)

    file_path = sys.argv[1]
    compute_conversation_cost(file_path)
