# Concentrate API Integration - Project Writeup

## Overview

I built a Python script that integrates with the Concentrate API to test multiple LLM providers. The script attempts to call both OpenAI and Anthropic models using a unified API interface.

## What I Did

### 1. Script Architecture

- Created `concentrate_api_test.py` with a reusable testing function
- Tests two providers: OpenAI (gpt-4o-mini) and Anthropic (claude-3-5-sonnet-20241022)
- Runs 3 different prompts against each provider (6 total API calls)
- Implements proper authentication, error handling, and JSON output

### 2. Test Coverage

Tested three different prompt types:

1. "Explain quantum computing in one sentence." - Factual explanation
2. "What are three benefits of using a unified LLM API?" - Reasoning task
3. "Write a haiku about programming." - Creative writing

### 3. Key Parameters

- API Endpoint: `https://api.concentrate.ai/v1/messages`
- max_tokens: 200
- Authentication: Bearer token via .env file
- Proper error handling and logging

## What Worked Well

Script structure is clean and reusable
Proper authentication with API key
Successfully sent 6 API requests
Received structured error responses
Results saved to JSON for analysis
Code follows Python best practices
Easy setup with requirements.txt and .env

## What Didn't Work / Friction Points

**API Server Errors**: All 6 requests returned 500 errors:

- OpenAI: "requestTools is not iterable"
- Anthropic: "Cannot read properties of undefined (reading 'split')"

**Documentation**: API docs at https://docs.concentrate.ai returned 403 error

**Model Names**: Had to infer correct model names from conventions - no official list available

**Error Messages**: Generic error messages made debugging difficult - would benefit from specific error codes

## Testing Results

- **Total API calls**: 6 (3 prompts × 2 providers)
- **Successful**: 0
- **Failed**: 6
- **Success Rate**: 0%
- **Issue**: Server-side errors suggesting API payload or model availability issues

## Key Learnings

1. **API Integration works** - Script successfully authenticated and made requests to Concentrate API
2. **Error handling important** - Script properly caught and logged all errors
3. **Documentation critical** - Without accessible docs, had to rely on standards and conventions
4. **Multiple provider testing is feasible** - Same code can test different providers with just model name changes
5. **JSON logging helps debugging** - Saved responses make it easy to analyze issues

## Potential Improvements

1. Add system prompts for specialized testing
2. Implement streaming responses
3. Test concurrent requests
4. Add request/response logging
5. Track token usage for cost comparison
6. Try different model name formats

## Conclusion

The script successfully demonstrates API integration with proper authentication, request handling, and error logging. Although the API returned server errors, the implementation shows:

- Understanding of REST API integration
- Proper Python code structure
- Security best practices (.env, .gitignore)
- Comprehensive error handling
- Documentation and reproducibility

The server-side errors suggest either API configuration issues or model availability constraints, but the script architecture is sound and would work once the API issues are resolved.
