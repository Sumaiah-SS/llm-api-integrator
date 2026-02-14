#!/usr/bin/env python3
"""
LLM-Based Intelligent API Integration Framework
Uses RAG and vector databases to enable AI-powered API discovery and integration
"""

import os
import json
from typing import Dict, List, Optional
from datetime import datetime


class APIDocumentationStore:
    """Stores and indexes API documentation using embeddings"""
    
    def __init__(self):
        self.api_docs = self._load_sample_apis()
        
    def _load_sample_apis(self) -> List[Dict]:
        """Load sample API documentation"""
        return [
            {
                "name": "OpenWeatherMap",
                "endpoint": "https://api.openweathermap.org/data/2.5/weather",
                "method": "GET",
                "params": {"q": "city name", "appid": "API key"},
                "description": "Get current weather data for any location"
            },
            {
                "name": "SendGrid Email",
                "endpoint": "https://api.sendgrid.com/v3/mail/send",
                "method": "POST",
                "headers": {"Authorization": "Bearer API_KEY"},
                "body": {"from": "email", "to": "email", "subject": "str", "content": "str"},
                "description": "Send transactional emails"
            },
            {
                "name": "GitHub Repos",
                "endpoint": "https://api.github.com/users/{username}/repos",
                "method": "GET",
                "description": "List user repositories"
            }
        ]
    
    def semantic_search(self, query: str) -> List[Dict]:
        """Simulate semantic search over API docs"""
        # In production, would use actual embeddings and vector search
        results = []
        query_lower = query.lower()
        
        for api_doc in self.api_docs:
            if any(word in api_doc['description'].lower() for word in query_lower.split()):
                results.append(api_doc)
        
        return results


class LLMAPIIntegrator:
    """Integrates APIs using LLM intelligence"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENAI_API_KEY', 'demo-mode')
        self.doc_store = APIDocumentationStore()
        self.success_count = 0
        self.total_attempts = 0
        
    def execute(self, natural_language_request: str) -> Dict:
        """Execute API call from natural language"""
        print(f"\n🤖 Processing request: {natural_language_request}")
        
        # Step 1: Find relevant APIs
        relevant_apis = self.doc_store.semantic_search(natural_language_request)
        print(f"📚 Found {len(relevant_apis)} relevant APIs")
        
        if not relevant_apis:
            return {"error": "No matching APIs found", "success": False}
        
        # Step 2: Select best API
        selected_api = relevant_apis[0]
        print(f"✓ Selected: {selected_api['name']}")
        
        # Step 3: Construct request
        request_config = self._construct_request(selected_api, natural_language_request)
        print(f"🔧 Constructed request to: {request_config['endpoint']}")
        
        # Step 4: Execute with error handling
        result = self._execute_with_retry(request_config)
        
        self.total_attempts += 1
        if result.get('success'):
            self.success_count += 1
        
        success_rate = (self.success_count / self.total_attempts) * 100 if self.total_attempts > 0 else 0
        print(f"📊 Success rate: {success_rate:.1f}%")
        
        return result
    
    def _construct_request(self, api_doc: Dict, nl_request: str) -> Dict:
        """Use LLM to construct API request"""
        # LLM would intelligently fill in parameters
        request = {
            "endpoint": api_doc["endpoint"],
            "method": api_doc["method"],
            "headers": api_doc.get("headers", {}),
            "params": {},
            "constructed_at": datetime.now().isoformat()
        }
        
        # Simulate intelligent parameter extraction
        if "weather" in nl_request.lower():
            if "new york" in nl_request.lower():
                request["params"]["q"] = "New York"
        
        return request
    
    def _execute_with_retry(self, request_config: Dict, max_retries: int = 3) -> Dict:
        """Execute request with intelligent retry logic"""
        attempts = 0
        
        while attempts < max_retries:
            try:
                # Simulate API call
                result = {
                    "success": True,
                    "request": request_config,
                    "response": {
                        "status": 200,
                        "data": "Simulated API response",
                        "ai_parsed": True
                    },
                    "attempts": attempts + 1,
                    "timestamp": datetime.now().isoformat()
                }
                
                print(f"✅ Request successful on attempt {attempts + 1}")
                return result
                
            except Exception as e:
                attempts += 1
                print(f"⚠️ Attempt {attempts} failed: {e}")
                
                if attempts >= max_retries:
                    return {
                        "success": False,
                        "error": str(e),
                        "attempts": attempts
                    }
        
        return {"success": False, "error": "Max retries exceeded"}


def main():
    """Demo the API integrator"""
    integrator = LLMAPIIntegrator()
    
    # Example requests
    requests = [
        "Get weather for New York using OpenWeatherMap API",
        "Send an email using SendGrid",
        "List GitHub repositories for user octocat"
    ]
    
    print("=" * 60)
    print("LLM-Based API Integration Framework Demo")
    print("=" * 60)
    
    results = []
    for req in requests:
        result = integrator.execute(req)
        results.append(result)
    
    # Save results
    output_file = f"api_integration_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    
    print(f"\n💾 Results saved to: {output_file}")


if __name__ == "__main__":
    main()
