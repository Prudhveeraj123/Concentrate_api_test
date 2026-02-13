# Concentrate API Testing Script

A simple Python script to test the Concentrate AI unified API with multiple LLM providers (OpenAI and Anthropic).

## Overview

This project demonstrates how to use the Concentrate API to interact with multiple language models through a single interface. It tests the API with different prompts and parameters, showcasing the ease of switching between providers.

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Your API Key

1. Go to https://concentrate.ai/dashboard
2. Sign in or create an account
3. Generate a free API key (comes with free credits)
4. Copy the API key

### 3. Configure Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your Concentrate API key:

```
CONCENTRATE_API_KEY=your_actual_api_key_here
```

**Important:** Never commit `.env` to version control. Use `.env.example` as a template.

## Running the Script

```bash
python concentrate_api_test.py
```

### Expected Output

The script will:

1. Test 3 different prompts with OpenAI's gpt-4o-mini
2. Test the same 3 prompts with Anthropic's Claude
3. Display results for each test in real-time
4. Save detailed results to `test_results.json`

### Sample Prompts Tested

- "Explain quantum computing in one sentence."
- "What are three benefits of using a unified LLM API?"
- "Write a haiku about programming."

## Features

- **Multi-provider testing**: Tests both OpenAI and Anthropic models
- **Flexible parameters**: Adjustable temperature, max_tokens, and prompts
- **Error handling**: Gracefully handles API failures
- **JSON output**: Detailed results saved for analysis
- **Real-time feedback**: Shows progress as tests run

## API Parameters Used

- `model`: Specifies the provider and model to use
- `temperature`: Controls output randomness (0.7 in this test)
- `max_tokens`: Limits response length (200 in this test)
- `messages`: Conversation format with role and content

## Test Variations

You can modify the script to test:

- Different temperature settings (0.0 = deterministic, 1.0 = creative)
- Different model names available on Concentrate
- Longer/shorter responses with `max_tokens`
- Different prompts and prompt styles
- System prompts for specific use cases

## Output Files

- `test_results.json`: Detailed results from all tests

## Troubleshooting

### "CONCENTRATE_API_KEY not found"

- Make sure you created `.env` file
- Verify the key is correctly entered
- Restart your terminal after creating `.env`

### API Returns 401 Unauthorized

- Check that your API key is valid
- Verify the key hasn't expired
- Generate a new key if needed

### API Returns 429 (Rate Limited)

- You've hit rate limits
- Wait a moment before running again
- Check your account for usage

### Different Response Formats

- Different models may format responses differently
- The script normalizes responses from both providers

## Example Results

```json
{
  "prompt": "Explain quantum computing in one sentence.",
  "provider": "OpenAI",
  "model": "gpt-4o-mini",
  "status": "success",
  "response": "Quantum computing uses quantum bits (qubits) that exploit superposition and entanglement..."
}
```

## Next Steps

1. Explore different prompts and parameters
2. Try other models available on Concentrate
3. Implement caching with Concentrate's built-in caching
4. Test cost optimization with least-cost routing
5. Build a production application using Concentrate

## API Documentation

For more details about the Concentrate API:

- Docs: https://docs.concentrate.ai
- Dashboard: https://concentrate.ai/dashboard
- Support: https://concentrate.ai/support

## Notes

- This script uses only the basic messaging functionality
- Multimodal, embeddings, and speech are not yet supported by Concentrate
- All testing uses the free credits provided
- No external dependencies beyond requests and python-dotenv

## License

MIT
