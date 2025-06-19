#!/usr/bin/env python3
"""
Test script to verify Qwen API integration

This script tests the Qwen API integration by making a simple call to verify
that the configuration is working correctly.

Usage:
    python -m backend.tests.test_qwen_integration

Make sure to set QWEN_API_KEY environment variable before running.
"""

import os
import asyncio
import sys

# Import using proper Python package structure
from services.llm import make_llm_api_call

async def test_qwen_integration():
    """Test Qwen API integration"""
    
    # Check if API key is set
    if not os.getenv('QWEN_API_KEY'):
        print("❌ QWEN_API_KEY environment variable not set")
        print("Please set your Qwen API key: export QWEN_API_KEY='your-key-here'")
        return False
    
    print("🧪 Testing Qwen API integration...")
    
    test_messages = [
        {"role": "user", "content": "Hello! Can you briefly introduce yourself?"}
    ]
    
    try:
        print("📡 Making API call to qwen-plus-latest...")
        response = await make_llm_api_call(
            model_name="openai/qwen-plus-latest",
            messages=test_messages,
            temperature=0.7,
            max_tokens=100
        )
        
        print("✅ Success! Qwen API is working correctly.")
        print(f"Model used: {response.model}")
        print(f"Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ Error testing Qwen API: {str(e)}")
        print("Please check your API key and network connection.")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_qwen_integration())
    sys.exit(0 if success else 1)
