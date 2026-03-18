
# Conversation Cost Calculator

## Overview

A Python script to compute the total cost of conversations exported from OpenWebUI. The script extracts cost information from assistant messages and calculates the total amount spent on a conversation.

## Use Case

Monitor and analyze expenses for LLM conversations

## Design Approach

### JSON Structure Handling

The script is designed to handle the specific JSON structure exported from an OpenWebUI conversation

- Input is an array of conversation objects
- Each conversation contains a `chat` object with a nested `messages` list

### Cost Extraction Logic

- Only processes messages with `role: "assistant"`
- Extracts cost from `usage.cost` field
- Missing cost fields are treated as 0
- Non-numeric cost values generate warnings but don't break execution

### Error Handling

- Validates file existence and JSON format
- Checks for expected data structures
- Provides clear error messages for debugging

## How to Use

### Prerequisites

- Python 3.6 or higher
- JSON conversation export from OpenWebUI

### Run the Script

```
python compute_cost.py <path_to_exported_json>
```

Example:
```
python compute_cost.py chat-export-1773830200619.json
```

### Expected Output

```
Found 12 total messages in the file.

Analysis Results:
Total messages processed: 12
Assistant messages found: 6
Total conversation cost: $0.00346770
```

## Common Errors & Solutions

### File Not Found

```
Error: File 'conversation.json' not found.
```
**Solution**: Verify the file path and ensure the file exists in the specified location.

### Invalid JSON Format

```
Error: File is not valid JSON.
```

**Solution**:

- Re-export the conversation from OpenWebUI
- Check for file corruption
- Validate JSON using online tools like jsonlint.com

### No Messages Found

```
Error: No messages found in the JSON structure.
```

**Solution**:

- Verify the JSON contains the expected `chat.messages` structure
- Check if the conversation contains any messages
- Ensure you're using the correct export format

### No Costs Found

```
Note: No costs were found in assistant messages.
```

**Solution**:

- Verify the backend model/provider supports cost tracking
- Check if `usage.cost` field exists in assistant messages
- Some local models (like Ollama) may not provide cost data

### Non-numeric Cost Warning

```
Warning: Non-numeric cost found in message [message_id]
```

**Solution**:

- The script will skip non-numeric values
- Check the specific message in the JSON for malformed data
- Manual inspection may be needed for affected messages


## Sample Data Structure

Exected structure for OpenWebUI conversation exported to JSON
```
[
  {
    ...
    "chat": {
      ...
      "messages": [
        {
          "role": "assistant",
          "usage": {
            "cost": 0.000054545,
            ...
          }
        },
        {
          "role": "user",
        },
        ...
      ]
    }
  }
]
```

## Notes

- Only assistant messages are counted (user messages have no cost)
- The script assumes USD currency for all costs
- Works with any OpenWebUI backend that provides usage.cost data