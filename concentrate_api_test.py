import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize API variables
CONCENTRATE_API_KEY = os.getenv("CONCENTRATE_API_KEY")
CONCENTRATE_API_URL = "https://api.concentrate.ai/v1/messages"

def test_with_provider(provider_name, model_name, prompts):
    """Test Concentrate API with a specific provider and model"""
    
    print(f"\n{'='*60}")
    print(f"Testing with Provider: {provider_name}")
    print(f"Model: {model_name}")
    print(f"{'='*60}\n")
    
    results = []
    
    for i, prompt in enumerate(prompts, 1):
        print(f"Prompt {i}: {prompt}")
        
        try:
            # Make API request to Concentrate
            headers = {
                "Authorization": f"Bearer {CONCENTRATE_API_KEY}",
                "Content-Type": "application/json"
            }
            
            # Correct payload WITH max_tokens
            payload = {
                "model": model_name,
                "max_tokens": 200,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
            
            response = requests.post(CONCENTRATE_API_URL, headers=headers, json=payload, timeout=15)
            
            if response.status_code == 200:
                data = response.json()
                
                # Try multiple ways to extract response
                result_text = None
                
                # Try Anthropic format first
                if "content" in data and isinstance(data["content"], list):
                    if len(data["content"]) > 0:
                        result_text = data["content"][0].get("text", "")
                
                # Try OpenAI format
                if not result_text and "choices" in data:
                    result_text = data["choices"][0]["message"]["content"]
                
                # Fallback
                if not result_text:
                    result_text = str(data)
                
                print(f"✓ SUCCESS!\n")
                print(f"  Response: {result_text[:200]}\n")
                
                results.append({
                    "prompt": prompt,
                    "provider": provider_name,
                    "model": model_name,
                    "status": "success",
                    "response": result_text
                })
            else:
                error_msg = response.text
                print(f"✗ Error (Status {response.status_code})\n")
                print(f"  Details: {error_msg[:150]}\n")
                
                results.append({
                    "prompt": prompt,
                    "provider": provider_name,
                    "model": model_name,
                    "status": "failed",
                    "error": error_msg,
                    "status_code": response.status_code
                })
        
        except requests.exceptions.Timeout:
            print(f"✗ Timeout: Request took too long\n")
            results.append({
                "prompt": prompt,
                "provider": provider_name,
                "model": model_name,
                "status": "failed",
                "error": "Request timeout"
            })
        
        except Exception as e:
            print(f"✗ Exception: {str(e)}\n")
            results.append({
                "prompt": prompt,
                "provider": provider_name,
                "model": model_name,
                "status": "failed",
                "error": str(e)
            })
    
    return results

def main():
    """Main function to run tests with different providers"""
    
    if not CONCENTRATE_API_KEY:
        print("ERROR: CONCENTRATE_API_KEY not found in .env file")
        print("Please create a .env file with your API key:")
        print("CONCENTRATE_API_KEY=your_key_here")
        return
    
    print("Starting Concentrate API Tests...")
    print(f"Endpoint: {CONCENTRATE_API_URL}\n")
    
    # Define test prompts
    prompts = [
        "Explain quantum computing in one sentence.",
        "What are three benefits of using a unified LLM API?",
        "Write a haiku about programming."
    ]
    
    # Test configurations
    test_configs = [
        ("OpenAI", "gpt-4o-mini"),
        ("Anthropic", "claude-3-5-sonnet-20241022")
    ]
    
    all_results = []
    
    # Run tests for each provider
    for provider, model in test_configs:
        results = test_with_provider(provider, model, prompts)
        all_results.extend(results)
    
    # Save results to JSON
    with open("test_results.json", "w") as f:
        json.dump(all_results, f, indent=2)
    
    print(f"\n{'='*60}")
    print("Testing Complete!")
    print(f"Results saved to: test_results.json")
    print(f"{'='*60}\n")
    
    # Summary
    successful = sum(1 for r in all_results if r["status"] == "success")
    failed = sum(1 for r in all_results if r["status"] == "failed")
    
    print(f"Summary:")
    print(f"  Total Tests: {len(all_results)}")
    print(f"  Successful: {successful}")
    print(f"  Failed: {failed}")
    if len(all_results) > 0:
        print(f"  Success Rate: {(successful/len(all_results)*100):.1f}%")
        
    # Show which tests failed (for debugging)
    if failed > 0:
        print(f"\nFailed tests:")
        for result in all_results:
            if result["status"] == "failed":
                print(f"  - {result['provider']} ({result['model']}): {result.get('error', 'Unknown error')[:80]}")

if __name__ == "__main__":
    main()
