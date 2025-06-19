# Qwen API Integration Summary

This document summarizes the changes made to integrate the official Qwen API from Alibaba DashScope instead of using OpenRouter for Qwen models.

## Changes Made

### 1. Configuration (`backend/utils/config.py`)
- Added `QWEN_API_KEY` configuration field
- Added `QWEN_API_BASE` configuration field with default value `https://dashscope.aliyuncs.com/compatible-mode/v1`

### 2. LLM Service (`backend/services/llm.py`)
- Updated `setup_api_keys()` function to include Qwen in the providers list
- Added Qwen API key setup with proper environment variable mapping (`DASHSCOPE_API_KEY`)
- Added Qwen-specific parameter handling in `prepare_params()` function
- Added `test_qwen()` function for integration testing

### 3. Model Constants (`backend/utils/constants.py`)
- Replaced all occurrences of `openrouter/qwen/qwen3-235b-a22b` with `qwen-plus-latest` across all tier levels
- Updated the `qwen3` alias to point to `qwen-plus-latest` instead of the OpenRouter version

### 4. Setup Script (`setup.py`)
- Added Qwen as provider option #4 in the setup wizard
- Added Qwen to provider selection logic
- Added Qwen model aliases: `['qwen-plus-latest', 'qwen-turbo', 'qwen-max']`
- Updated Qwen configuration section with correct API base URL and model defaults

### 5. Environment Configuration (`backend/.env.example`)
- Added `QWEN_API_KEY` and `QWEN_API_BASE` to the example environment file

### 6. Documentation (`docs/SELF-HOSTING.md`)
- Added Qwen (Alibaba DashScope) to the list of supported LLM providers

### 7. Test Script (`backend/test_qwen_integration.py`)
- Created a standalone test script to verify the Qwen API integration

## API Configuration

The integration uses the OpenAI-compatible endpoint from Alibaba's DashScope:

- **API Base**: `https://dashscope.aliyuncs.com/compatible-mode/v1`
- **Authentication**: Uses `DASHSCOPE_API_KEY` (mapped from `QWEN_API_KEY` config)
- **Models**: `qwen-plus-latest`, `qwen-turbo`, `qwen-max`

## Migration from OpenRouter

Users who were previously using Qwen models through OpenRouter will now use the official Qwen API directly. This provides:

1. **Better Performance**: Direct API access without OpenRouter overhead
2. **More Model Options**: Access to the full range of Qwen models
3. **Cost Efficiency**: Direct billing from Alibaba instead of OpenRouter markup
4. **Official Support**: Access to the latest Qwen model features and updates

## Environment Setup

To use Qwen models, set the following environment variables:

```bash
export QWEN_API_KEY="your-qwen-api-key-here"
export QWEN_API_BASE="https://dashscope.aliyuncs.com/compatible-mode/v1"
```

Or add them to your `.env` file:

```
QWEN_API_KEY=your-qwen-api-key-here
QWEN_API_BASE=https://dashscope.aliyuncs.com/compatible-mode/v1
```

## Testing

To verify the integration works correctly, run:

```bash
cd backend
python test_qwen_integration.py
```

Make sure to set your `QWEN_API_KEY` environment variable before running the test.

## Backward Compatibility

The changes maintain backward compatibility - existing OpenRouter configurations will continue to work. Users can gradually migrate to the official Qwen API by updating their environment variables and model selections.
