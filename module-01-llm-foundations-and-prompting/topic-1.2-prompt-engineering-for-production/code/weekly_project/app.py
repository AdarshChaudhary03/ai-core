#!/usr/bin/env python3
"""
Prompt Optimizer - Minimal CLI for Testing LLMs
================================================
This one-file app tests prompts across Ollama (local), Claude, and Gemini simultaneously.
It scores responses and suggests improvements - perfect for learning prompt engineering!

✓ Ollama: Free, runs locally (no API key needed)
✓ Claude: Optional (requires ANTHROPIC_API_KEY with credits)
✓ Gemini: Optional (requires GOOGLE_API_KEY)

Usage:
    python app.py

Setup:
    1. pip install -r requirements.txt
    2. Install Ollama: https://ollama.ai/
    3. Run: ollama run llama3.2 (in another terminal)
    4. Optional: Create .env with Claude/Gemini API keys
    5. Run: python app.py
"""

import os
import sys
import json
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# API imports
try:
    from openai import OpenAI
    from anthropic import Anthropic
    import google.generativeai as genai
except ImportError:
    print("❌ Missing dependencies. Run: pip install -r requirements.txt")
    sys.exit(1)


class PromptOptimizer:
    """Test prompts across multiple LLMs"""
    
    def __init__(self):
        """Initialize API clients"""
        # Ollama client (local LLM server - no API key needed)
        self.openai_client = OpenAI(base_url="http://localhost:11434/v1", api_key='ollama')
        self.ollama_available = True
        
        # Claude client - optional (requires API credits)
        self.claude_available = False
        if os.getenv("ANTHROPIC_API_KEY"):
            try:
                self.anthropic_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
                self.claude_available = True
            except Exception as e:
                self.anthropic_client = None
        
        # Gemini client - optional (requires API key)
        self.gemini_available = False
        if os.getenv("GOOGLE_API_KEY"):
            try:
                genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
                self.gemini_model = genai.GenerativeModel("gemini-2.5-flash")
                self.gemini_available = True
            except Exception as e:
                self.gemini_model = None
        
        self.results = {}
        self.scores = {}
    
    def test_with_openai(self, prompt: str) -> Dict[str, Any]:
        """Test with Ollama (local LLM - llama3.2)"""
        try:
            print("  📝 Testing Ollama (llama3.2)...", end="", flush=True)
            start = time.time()
            
            response = self.openai_client.chat.completions.create(
                model="llama3.2",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.7
            )
            
            latency = time.time() - start
            text = response.choices[0].message.content
            tokens = response.usage.total_tokens
            cost = 0  # Free - runs locally
            
            print(f" ✓ ({tokens} tokens, {latency:.2f}s)")
            
            return {
                "provider": "Ollama (llama3.2)",
                "response": text,
                "tokens": tokens,
                "latency": round(latency, 2),
                "cost": round(cost, 4)
            }
        except Exception as e:
            print(f" ✗ Error: {str(e)}")
            return None
    
    def test_with_claude(self, prompt: str) -> Dict[str, Any]:
        """Test with Claude 3 Opus"""
        if not self.claude_available:
            print("  📝 Testing Claude 3 Opus... ⚠️  Skipped (no API access)")
            return None
        try:
            print("  📝 Testing Claude 3 Opus...", end="", flush=True)
            start = time.time()
            
            response = self.anthropic_client.messages.create(
                model="claude-opus-4-6",
                max_tokens=500,
                messages=[{"role": "user", "content": prompt}]
            )
            
            latency = time.time() - start
            text = response.content[0].text
            tokens = response.usage.input_tokens + response.usage.output_tokens
            cost = (tokens / 1000) * 0.008  # Rough estimate
            
            print(f" ✓ ({tokens} tokens, {latency:.2f}s)")
            
            return {
                "provider": "Claude 3 Opus",
                "response": text,
                "tokens": tokens,
                "latency": round(latency, 2),
                "cost": round(cost, 4)
            }
        except Exception as e:
            print(f" ✗ Error: {str(e)}")
            return None
    
    def test_with_gemini(self, prompt: str) -> Dict[str, Any]:
        """Test with Google Gemini"""
        if not self.gemini_available:
            print("  📝 Testing Gemini 2.0 Flash... ⚠️  Skipped (no API access)")
            return None
        try:
            print("  📝 Testing Gemini 2.0 Flash...", end="", flush=True)
            start = time.time()
            
            response = self.gemini_model.generate_content(prompt)
            
            latency = time.time() - start
            text = response.text
            tokens = len(text.split())  # Estimate
            cost = 0.0001  # Very cheap
            
            print(f" ✓ (~{tokens} tokens, {latency:.2f}s)")
            
            return {
                "provider": "Gemini 2.0 Flash",
                "response": text,
                "tokens": tokens,
                "latency": round(latency, 2),
                "cost": round(cost, 4)
            }
        except Exception as e:
            print(f" ✗ Error: {str(e)}")
            return None
    
    def score_response(self, prompt: str, response: str, provider: str) -> Dict[str, Any]:
        """Score a response using Ollama as judge"""
        try:
            eval_prompt = f"""
Score this response on a 1-5 scale for:
1. Accuracy (is it correct?)
2. Clarity (easy to understand?)
3. Completeness (fully answers the prompt?)
4. Usefulness (how helpful is it?)

PROMPT: {prompt}

RESPONSE: {response}

Reply with JSON only: {{"accuracy": X, "clarity": X, "completeness": X, "usefulness": X}}
"""
            
            response_obj = self.openai_client.chat.completions.create(
                model="llama3.2",
                messages=[{"role": "user", "content": eval_prompt}],
                max_tokens=100,
                temperature=0
            )
            
            score_text = response_obj.choices[0].message.content
            
            # Parse JSON
            json_start = score_text.find('{')
            json_end = score_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                scores = json.loads(score_text[json_start:json_end])
                overall = sum(scores.values()) / len(scores)
                scores["overall"] = round(overall, 1)
                return scores
            return {"error": "Could not parse score"}
        except Exception as e:
            return {"error": str(e)}
    
    def suggest_improvements(self, prompt: str) -> str:
        """Suggest ways to improve the prompt using Ollama"""
        try:
            improvement_prompt = f"""
The user provided this prompt to multiple LLMs:
"{prompt}"

Suggest 3 specific ways to improve this prompt to get better responses.
Focus on: clarity, specificity, context, and desired format.
Be concise."""
            
            response = self.openai_client.chat.completions.create(
                model="llama3.2",
                messages=[{"role": "user", "content": improvement_prompt}],
                max_tokens=300,
                temperature=0.7
            )
            
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating suggestions: {str(e)}"
    
    def test_prompt(self, prompt: str):
        """Main function to test a prompt across all models"""
        print(f"\n🔄 Testing prompt across 3 models...\n")
        
        # Test all models
        results = {}
        openai_result = self.test_with_openai(prompt)
        if openai_result:
            results["openai"] = openai_result
        
        claude_result = self.test_with_claude(prompt)
        if claude_result:
            results["claude"] = claude_result
        
        gemini_result = self.test_with_gemini(prompt)
        if gemini_result:
            results["gemini"] = gemini_result
        
        if not results:
            print("❌ Failed to get any responses. Check your API keys in .env")
            return
        
        # Score each response
        print(f"\n📊 Scoring responses...\n")
        for key, result in results.items():
            print(f"  Evaluating {result['provider']}...", end="", flush=True)
            scores = self.score_response(prompt, result["response"], result["provider"])
            self.scores[key] = scores
            if "overall" in scores:
                print(f" ✓ Score: {scores['overall']}/5")
            else:
                print(f" ⚠️  Could not score")
        
        # Display results
        self.display_results(prompt, results)
        
        # Save report
        self.save_report(prompt, results)
        
        # Suggest improvements
        print(f"\n💡 Generating improvement suggestions...\n")
        suggestions = self.suggest_improvements(prompt)
        print("IMPROVEMENT SUGGESTIONS:")
        print("=" * 80)
        print(suggestions)
        print("=" * 80)
    
    def display_results(self, prompt: str, results: Dict):
        """Display formatted results"""
        print(f"\n{'=' * 80}")
        print(f"RESULTS FOR: {prompt[:60]}{'...' if len(prompt) > 60 else ''}")
        print(f"{'=' * 80}\n")
        
        for key, result in results.items():
            scores = self.scores.get(key, {})
            overall_score = scores.get("overall", "N/A")
            
            print(f"🎯 {result['provider']}")
            print(f"   Overall Score: {overall_score}/5")
            print(f"   Accuracy: {scores.get('accuracy', 'N/A')}/5")
            print(f"   Clarity: {scores.get('clarity', 'N/A')}/5")
            print(f"   Completeness: {scores.get('completeness', 'N/A')}/5")
            print(f"   Usefulness: {scores.get('usefulness', 'N/A')}/5")
            print(f"   Tokens: {result['tokens']} | Latency: {result['latency']}s | Cost: ${result['cost']}")
            print(f"\n   Response Preview: {result['response'][:200]}...\n")
            print("-" * 80 + "\n")
    
    def save_report(self, prompt: str, results: Dict):
        """Save report to JSON"""
        report = {
            "timestamp": datetime.now().isoformat(),
            "prompt": prompt,
            "results": results,
            "scores": self.scores,
            "comparison": {
                "best_quality": max(self.scores.items(), 
                                   key=lambda x: x[1].get("overall", 0))[0] if self.scores else "N/A",
                "fastest": min(results.items(), 
                              key=lambda x: x[1]["latency"])[0] if results else "N/A",
                "cheapest": min(results.items(), 
                               key=lambda x: x[1]["cost"])[0] if results else "N/A"
            }
        }
        
        # Create reports directory
        Path("reports").mkdir(exist_ok=True)
        
        filename = f"reports/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n✓ Report saved to: {filename}")


def main():
    """Main CLI loop"""
    print("\n" + "=" * 80)
    print("🤖 PROMPT OPTIMIZER - Ollama + Claude + Gemini Comparison")
    print("=" * 80 + "\n")
    
    # Check for Ollama server
    try:
        test_client = OpenAI(base_url="http://localhost:11434/v1", api_key='ollama')
        test_client.chat.completions.create(
            model="llama3.2",
            messages=[{"role": "user", "content": "hi"}],
            max_tokens=1
        )
        print("✓ Ollama is running (llama3.2 available)")
    except Exception as e:
        print("❌ Ollama not running!")
        print("   Install from https://ollama.ai/")
        print("   Then run: ollama run llama3.2")
        sys.exit(1)
    
    # Check optional APIs
    if os.getenv("ANTHROPIC_API_KEY"):
        print("✓ Claude API key found")
    else:
        print("⚠️  Claude skipped (no ANTHROPIC_API_KEY)")
    
    if os.getenv("GOOGLE_API_KEY"):
        print("✓ Gemini API key found")
    else:
        print("⚠️  Gemini skipped (no GOOGLE_API_KEY)\n")
    
    optimizer = PromptOptimizer()
    
    # Main menu
    while True:
        print("\nWhat would you like to do?")
        print("  1. Test a custom prompt")
        print("  2. Test an example prompt")
        print("  3. Exit")
        print()
        
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == "1":
            prompt = input("\nEnter your prompt: ").strip()
            if prompt:
                optimizer.test_prompt(prompt)
            else:
                print("❌ No prompt entered")
        
        elif choice == "2":
            examples = [
                "What is machine learning?",
                "Explain quantum computing simply.",
                "Write a Python function that calculates Fibonacci numbers.",
                "What are the benefits of renewable energy?"
            ]
            
            print("\nExample prompts:")
            for i, ex in enumerate(examples, 1):
                print(f"  {i}. {ex}")
            
            ex_choice = input("\nSelect example (1-4): ").strip()
            try:
                example_idx = int(ex_choice) - 1
                if 0 <= example_idx < len(examples):
                    optimizer.test_prompt(examples[example_idx])
                else:
                    print("❌ Invalid choice")
            except ValueError:
                print("❌ Invalid input")
        
        elif choice == "3":
            print("\n👋 Goodbye!\n")
            break
        
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!\n")
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        print("Make sure your .env file has valid API keys.")
