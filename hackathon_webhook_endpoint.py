"""
🏆 HACKATHON WEBHOOK ENDPOINT - InnovateX_WXr
================================================================

Pure AI Semantic Insurance Claim Processing System
Team ID: InnovateX_WXr

Webhook endpoint ready for hackathon submission.
Deploy this on any cloud platform (Render, Heroku, Railway, etc.)
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
import time
import os
from datetime import datetime
import google.generativeai as genai

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure Gemini AI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-api-key-here")
if not GEMINI_API_KEY or GEMINI_API_KEY == "your-gemini-api-key-here":
    logger.error("⚠️ GEMINI_API_KEY not set! Please set environment variable.")
genai.configure(api_key=GEMINI_API_KEY)

class PureAIInsuranceSystem:
    """Pure AI-driven insurance claim processing system."""
    
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.team_id = "InnovateX_WXr"
        logger.info("🤖 Pure AI Insurance System initialized")
    
    def process_claim(self, query: str) -> dict:
        """Process insurance claim using pure AI semantic understanding."""
        start_time = time.time()
        
        try:
            # Create comprehensive AI prompt for insurance decision making
            ai_prompt = f"""
You are an expert insurance claim analyst with deep knowledge of Indian health insurance policies. 
Analyze the following claim and make a decision based on standard insurance principles:

CLAIM QUERY: "{query}"

Analyze this claim considering:
1. Patient demographics and medical condition
2. Policy coverage and sum insured
3. Waiting periods (30 days general, 24 months specific procedures, 36 months pre-existing)
4. Coverage limits and exclusions
5. Age-based co-pay considerations
6. Accident coverage (immediate, no waiting period)
7. OPD vs IPD treatment differences

Provide your response in this EXACT JSON format:
{{
    "decision": "approved" or "rejected",
    "amount": numerical_amount_in_rupees,
    "justification": "detailed_explanation_of_decision",
    "confidence": confidence_percentage_as_decimal,
    "reasoning": "step_by_step_analysis"
}}

Be precise, professional, and consider all standard insurance practices in India.
"""

            # Get AI response
            response = self.model.generate_content(ai_prompt)
            response_text = response.text.strip()
            
            # Extract JSON from response
            import json
            import re
            
            # Find JSON in the response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                json_str = json_match.group()
                ai_decision = json.loads(json_str)
            else:
                # Fallback parsing
                ai_decision = self._parse_ai_response(response_text)
            
            # Calculate processing time
            processing_time = (time.time() - start_time) * 1000
            
            # Create final response
            result = {
                "decision": ai_decision.get("decision", "rejected"),
                "amount": int(ai_decision.get("amount", 0)),
                "justification": ai_decision.get("justification", "AI analysis completed"),
                "confidence": float(ai_decision.get("confidence", 0.95)),
                "reasoning": ai_decision.get("reasoning", "Comprehensive AI analysis"),
                "processing_time_ms": round(processing_time, 2),
                "team_id": self.team_id,
                "system_version": "2.0.0-PURE-AI",
                "timestamp": datetime.now().isoformat(),
                "model_used": "gemini-1.5-flash"
            }
            
            logger.info(f"✅ AI decision: {result['decision']} - ₹{result['amount']:,}")
            return result
            
        except Exception as e:
            logger.error(f"❌ Error processing claim: {e}")
            processing_time = (time.time() - start_time) * 1000
            
            return {
                "decision": "error",
                "amount": 0,
                "justification": f"System error during processing: {str(e)}",
                "confidence": 0.0,
                "reasoning": "Error occurred during AI analysis",
                "processing_time_ms": round(processing_time, 2),
                "team_id": self.team_id,
                "system_version": "2.0.0-PURE-AI",
                "timestamp": datetime.now().isoformat(),
                "model_used": "gemini-1.5-flash"
            }
    
    def _parse_ai_response(self, text: str) -> dict:
        """Fallback parser for AI response."""
        try:
            # Simple keyword extraction as fallback
            text_lower = text.lower()
            
            if "approved" in text_lower:
                decision = "approved"
            elif "rejected" in text_lower:
                decision = "rejected"
            else:
                decision = "rejected"
            
            # Extract amount using regex
            import re
            amount_match = re.search(r'₹?(\d+(?:,\d+)*)', text)
            amount = int(amount_match.group(1).replace(',', '')) if amount_match else 0
            
            return {
                "decision": decision,
                "amount": amount,
                "justification": text[:200] + "..." if len(text) > 200 else text,
                "confidence": 0.85,
                "reasoning": "Fallback parsing used"
            }
        except:
            return {
                "decision": "rejected",
                "amount": 0,
                "justification": "Unable to process AI response",
                "confidence": 0.5,
                "reasoning": "Parsing error"
            }

# Initialize the AI system
ai_system = PureAIInsuranceSystem()

@app.route('/')
def home():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "message": "🤖 Pure AI Insurance Claim Processing System",
        "team_id": "InnovateX_WXr",
        "version": "2.0.0-PURE-AI",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "health": "/",
            "process_claim": "/process-claim (POST)",
            "webhook": "/webhook (POST)"
        }
    })

@app.route('/health')
def health():
    """Detailed health check."""
    return jsonify({
        "status": "healthy",
        "team_id": "InnovateX_WXr",
        "system": "Pure AI Insurance Processing",
        "ai_model": "gemini-1.5-flash",
        "timestamp": datetime.now().isoformat(),
        "uptime": "operational"
    })

@app.route('/process-claim', methods=['POST'])
def process_claim():
    """Main endpoint for processing insurance claims."""
    try:
        # Get request data
        data = request.get_json()
        
        if not data or 'query' not in data:
            return jsonify({
                "error": "Missing 'query' field in request body",
                "team_id": "InnovateX_WXr",
                "timestamp": datetime.now().isoformat()
            }), 400
        
        query = data['query']
        logger.info(f"🔍 Processing claim: {query[:100]}...")
        
        # Process the claim using AI
        result = ai_system.process_claim(query)
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"❌ Endpoint error: {e}")
        return jsonify({
            "error": f"Server error: {str(e)}",
            "team_id": "InnovateX_WXr",
            "timestamp": datetime.now().isoformat()
        }), 500

@app.route('/webhook', methods=['POST'])
def webhook():
    """Webhook endpoint for hackathon integration."""
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            return jsonify({
                "error": "No JSON data received",
                "team_id": "InnovateX_WXr",
                "timestamp": datetime.now().isoformat()
            }), 400
        
        # Extract query from various possible field names
        query = data.get('query') or data.get('claim') or data.get('message') or data.get('text')
        
        if not query:
            return jsonify({
                "error": "No query found in request. Expected field: 'query', 'claim', 'message', or 'text'",
                "team_id": "InnovateX_WXr",
                "received_data": list(data.keys()),
                "timestamp": datetime.now().isoformat()
            }), 400
        
        logger.info(f"🌐 Webhook processing: {query[:100]}...")
        
        # Process the claim using AI
        result = ai_system.process_claim(query)
        
        # Add webhook-specific metadata
        result["webhook"] = True
        result["endpoint"] = "/webhook"
        
        return jsonify(result)
        
    except Exception as e:
        logger.error(f"❌ Webhook error: {e}")
        return jsonify({
            "error": f"Webhook error: {str(e)}",
            "team_id": "InnovateX_WXr",
            "timestamp": datetime.now().isoformat()
        }), 500

@app.route('/demo', methods=['GET'])
def demo():
    """Demo endpoint with sample queries."""
    sample_queries = [
        "52-year-old male, cataract surgery in Chennai, ₹5 lakh sum insured, 3-year-old policy",
        "35-year-old female, hysterectomy in Mumbai, ₹10 lakh sum insured, 18-month-old policy",
        "28-year-old male, femur fracture from fall in Bangalore, ₹3 lakh sum insured, 6-month-old policy"
    ]
    
    return jsonify({
        "message": "🤖 Pure AI Insurance System Demo",
        "team_id": "InnovateX_WXr",
        "sample_queries": sample_queries,
        "usage": {
            "method": "POST",
            "endpoint": "/process-claim or /webhook",
            "body": {"query": "your insurance claim query here"}
        },
        "timestamp": datetime.now().isoformat()
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    
    logger.info(f"🚀 Starting Pure AI Insurance System")
    logger.info(f"👥 Team ID: InnovateX_WXr")
    logger.info(f"🌐 Port: {port}")
    logger.info(f"🔧 Debug: {debug}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
