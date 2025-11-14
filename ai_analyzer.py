"""
AI-Powered Content Analysis Engine
Provides intelligent analysis and recommendations for quotation emails using Gemini or OpenAI
"""
import logging
from typing import Dict, List, Optional, Tuple
import json
import re
from datetime import datetime
from config import Config

class AIAnalyzer:
    """AI-powered analysis of quotation emails with fallback to rule-based analysis"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # Check AI provider availability
        self.openai_available = self._check_openai_availability()
        self.gemini_available = self._check_gemini_availability()
        
        if self.gemini_available:
            self.logger.info("Gemini integration enabled")
        elif self.openai_available:
            self.logger.info("OpenAI integration enabled")
        else:
            self.logger.info("Using rule-based analysis (No AI providers available)")
    
    def _check_openai_availability(self) -> bool:
        """Check if OpenAI API is available and configured"""
        if not Config.OPENAI_API_KEY:
            return False
        
        try:
            import openai
            self.openai_client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
            return True
        except ImportError:
            self.logger.warning("OpenAI library not available")
            return False
        except Exception as e:
            self.logger.warning(f"OpenAI initialization failed: {e}")
            return False
    
    def _check_gemini_availability(self) -> bool:
        """Check if Gemini API is available and configured"""
        if not Config.GEMINI_API_KEY:
            return False
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=Config.GEMINI_API_KEY)
            self.gemini_client = genai
            return True
        except ImportError:
            self.logger.warning("Google GenerativeAI library not available")
            return False
        except Exception as e:
            self.logger.warning(f"Gemini initialization failed: {e}")
            return False
    
    def analyze_email(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Perform comprehensive AI analysis of quotation email"""
        try:
            analysis = {
                'timestamp': datetime.now().isoformat(),
                'confidence_score': 0.0,
                'summary': '',
                'key_insights': [],
                'risk_assessment': {},
                'recommendations': [],
                'action_items': [],
                'business_impact': '',
                'competitive_analysis': {},
                'response_strategy': {}
            }
            
            # Select AI provider based on configuration and availability
            if Config.AI_PROVIDER == 'gemini' and self.gemini_available:
                analysis = self._gemini_analysis(email_data, quotation_details)
                analysis['confidence_score'] = 0.9
            elif Config.AI_PROVIDER == 'openai' and self.openai_available:
                analysis = self._openai_analysis(email_data, quotation_details)
                analysis['confidence_score'] = 0.9
            elif self.gemini_available:
                analysis = self._gemini_analysis(email_data, quotation_details)
                analysis['confidence_score'] = 0.9
            elif self.openai_available:
                analysis = self._openai_analysis(email_data, quotation_details)
                analysis['confidence_score'] = 0.9
            else:
                analysis = self._rule_based_analysis(email_data, quotation_details)
                analysis['confidence_score'] = 0.7
            
            # Add common analysis components
            analysis.update(self._common_analysis(email_data, quotation_details))
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error in AI analysis: {e}")
            return self._fallback_analysis(email_data, quotation_details)
    
    def _openai_analysis(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Analysis using OpenAI GPT"""
        try:
            prompt = self._build_analysis_prompt(email_data, quotation_details)
            
            response = self.openai_client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": "You are a professional business analyst specializing in quotation and RFP analysis. Provide detailed, actionable insights."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.3
            )
            
            ai_response = response.choices[0].message.content
            
            # Parse AI response into structured format
            analysis = self._parse_ai_response(ai_response)
            analysis['confidence_score'] = 0.9  # High confidence for AI analysis
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"OpenAI analysis failed: {e}")
            return self._rule_based_analysis(email_data, quotation_details)
    
    def _gemini_analysis(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Analysis using Google Gemini"""
        try:
            prompt = self._build_analysis_prompt(email_data, quotation_details)
            
            model = self.gemini_client.GenerativeModel(Config.GEMINI_MODEL)
            response = model.generate_content(prompt)
            
            ai_response = response.text
            
            # Parse AI response into structured format
            analysis = self._parse_ai_response(ai_response)
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Gemini analysis failed: {e}")
            return self._rule_based_analysis(email_data, quotation_details)
    
    def _build_analysis_prompt(self, email_data: Dict, quotation_details: Dict) -> str:
        """Build comprehensive analysis prompt for AI"""
        subject = email_data.get('subject', '')
        body = email_data.get('body', '')
        sender = email_data.get('sender', '')
        requirements = quotation_details.get('requirements', [])
        urgency = quotation_details.get('urgency_level', 'unknown')
        
        prompt = f"""
Please analyze this quotation request email and provide detailed business insights:

Email Details:
- Subject: {subject}
- Sender: {sender}
- Urgency Level: {urgency}

Email Content:
{body[:2000]}...

Requirements Identified:
{chr(10).join([f"- {req}" for req in requirements[:10]])}

Please provide analysis in the following JSON format:

{{
    "summary": "2-3 sentence executive summary",
    "key_insights": [
        "insight 1",
        "insight 2",
        "insight 3"
    ],
    "risk_assessment": {{
        "financial_risk": "low/medium/high",
        "timeline_risk": "low/medium/high", 
        "complexity_risk": "low/medium/high",
        "overall_risk": "low/medium/high"
    }},
    "recommendations": [
        "specific recommendation 1",
        "specific recommendation 2"
    ],
    "action_items": [
        "immediate action 1",
        "immediate action 2"
    ],
    "business_impact": "assessment of business value and impact",
    "competitive_analysis": {{
        "market_position": "analysis",
        "competitive_advantage": "potential advantages",
        "price_sensitivity": "low/medium/high"
    }},
    "response_strategy": {{
        "priority": "immediate/standard/deferred",
        "approach": "recommended approach",
        "timeline": "suggested response timeline"
    }}
}}

Focus on actionable insights and specific business recommendations.
"""
        return prompt
    
    def _parse_ai_response(self, ai_response: str) -> Dict:
        """Parse AI response into structured dictionary"""
        try:
            # Try to extract JSON from response
            json_match = re.search(r'\{.*\}', ai_response, re.DOTALL)
            if json_match:
                json_str = json_match.group(0)
                return json.loads(json_str)
            else:
                # Fallback: parse structured text
                return self._parse_text_response(ai_response)
        except Exception as e:
            self.logger.error(f"Failed to parse AI response: {e}")
            return self._parse_text_response(ai_response)
    
    def _parse_text_response(self, text: str) -> Dict:
        """Parse AI response as structured text"""
        analysis = {
            'summary': text[:200] + '...' if len(text) > 200 else text,
            'key_insights': [],
            'risk_assessment': {'overall_risk': 'medium'},
            'recommendations': [],
            'action_items': [],
            'business_impact': 'Analysis completed',
            'competitive_analysis': {'market_position': 'assessing'},
            'response_strategy': {'priority': 'standard', 'approach': 'review required'}
        }
        
        # Extract insights (simple heuristic)
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('-') or line.startswith('•'):
                analysis['recommendations'].append(line[1:].strip())
        
        return analysis
    
    def _rule_based_analysis(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Rule-based analysis fallback"""
        try:
            analysis = {
                'summary': self._generate_summary(email_data, quotation_details),
                'key_insights': self._extract_key_insights(email_data, quotation_details),
                'risk_assessment': self._assess_risks(email_data, quotation_details),
                'recommendations': self._generate_recommendations(email_data, quotation_details),
                'action_items': self._generate_action_items(email_data, quotation_details),
                'business_impact': self._assess_business_impact(email_data, quotation_details),
                'competitive_analysis': self._competitive_analysis(email_data, quotation_details),
                'response_strategy': self._response_strategy(email_data, quotation_details)
            }
            
            analysis['confidence_score'] = 0.7  # Moderate confidence for rule-based
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Rule-based analysis failed: {e}")
            return self._fallback_analysis(email_data, quotation_details)
    
    def _generate_summary(self, email_data: Dict, quotation_details: Dict) -> str:
        """Generate summary using rule-based approach"""
        sender = email_data.get('sender', 'Unknown sender')
        subject = email_data.get('subject', 'No subject')
        urgency = quotation_details.get('urgency_level', 'unknown')
        
        summary = f"Quotation request from {sender} titled '{subject}'. "
        summary += f"Urgency level assessed as {urgency}. "
        
        requirements = quotation_details.get('requirements', [])
        if requirements:
            summary += f"Contains {len(requirements)} identified requirements."
        else:
            summary += "Requirements need manual review."
        
        return summary
    
    def _extract_key_insights(self, email_data: Dict, quotation_details: Dict) -> List[str]:
        """Extract key insights using rule-based approach"""
        insights = []
        
        # Analyze urgency
        urgency = quotation_details.get('urgency_level', 'unknown')
        if urgency == 'high':
            insights.append("High urgency quotation - immediate attention required")
        elif urgency == 'medium':
            insights.append("Medium priority quotation - standard response timeline")
        else:
            insights.append("Low urgency quotation - can be reviewed in standard workflow")
        
        # Analyze sender
        sender_email = email_data.get('sender_email', '')
        if any(domain in sender_email for domain in ['.com', '.org', '.co']):
            insights.append("Email from established business domain")
        
        # Analyze requirements count
        requirements = quotation_details.get('requirements', [])
        if len(requirements) > 5:
            insights.append("Complex quotation with multiple requirements")
        elif len(requirements) > 0:
            insights.append("Standard quotation with clear requirements")
        else:
            insights.append("Quotation needs detailed analysis for requirements extraction")
        
        return insights
    
    def _assess_risks(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Assess various risks"""
        risks = {
            'financial_risk': 'medium',
            'timeline_risk': 'medium',
            'complexity_risk': 'medium',
            'overall_risk': 'medium'
        }
        
        # Timeline risk based on urgency
        urgency = quotation_details.get('urgency_level', 'unknown')
        if urgency == 'high':
            risks['timeline_risk'] = 'high'
        elif urgency == 'low':
            risks['timeline_risk'] = 'low'
        
        # Complexity risk based on requirements
        requirements = quotation_details.get('requirements', [])
        if len(requirements) > 10:
            risks['complexity_risk'] = 'high'
        elif len(requirements) < 3:
            risks['complexity_risk'] = 'low'
        
        # Calculate overall risk
        risk_values = {'low': 1, 'medium': 2, 'high': 3}
        overall_score = sum(risk_values.get(risks[key], 2) for key in ['financial_risk', 'timeline_risk', 'complexity_risk'])
        avg_risk = overall_score / 3
        
        if avg_risk >= 2.5:
            risks['overall_risk'] = 'high'
        elif avg_risk <= 1.5:
            risks['overall_risk'] = 'low'
        else:
            risks['overall_risk'] = 'medium'
        
        return risks
    
    def _generate_recommendations(self, email_data: Dict, quotation_details: Dict) -> List[str]:
        """Generate recommendations"""
        recommendations = []
        
        urgency = quotation_details.get('urgency_level', 'unknown')
        if urgency == 'high':
            recommendations.append("Prioritize this quotation for immediate response")
            recommendations.append("Consider allocating dedicated resources for quick turnaround")
        
        requirements = quotation_details.get('requirements', [])
        if len(requirements) > 5:
            recommendations.append("Create detailed project breakdown to ensure complete coverage")
            recommendations.append("Involve technical team early for complex requirements assessment")
        
        sender_email = email_data.get('sender_email', '')
        if any(domain in sender_email for domain in ['.gov', '.edu']):
            recommendations.append("Government/Educational institution - follow compliance requirements")
        
        recommendations.append("Review company capabilities against listed requirements")
        recommendations.append("Prepare competitive pricing strategy")
        
        return recommendations
    
    def _generate_action_items(self, email_data: Dict, quotation_details: Dict) -> List[str]:
        """Generate immediate action items"""
        actions = []
        
        urgency = quotation_details.get('urgency_level', 'unknown')
        if urgency == 'high':
            actions.append("Schedule immediate internal review meeting")
            actions.append("Prepare preliminary response within 24 hours")
        else:
            actions.append("Schedule internal review meeting within 48 hours")
            actions.append("Begin requirements analysis and capability assessment")
        
        requirements = quotation_details.get('requirements', [])
        if requirements:
            actions.append("Create detailed requirements document")
        
        actions.append("Send acknowledgment email to requester")
        actions.append("Update CRM/lead tracking system")
        
        return actions
    
    def _assess_business_impact(self, email_data: Dict, quotation_details: Dict) -> str:
        """Assess business impact"""
        urgency = quotation_details.get('urgency_level', 'unknown')
        requirements = quotation_details.get('requirements', [])
        
        if urgency == 'high' and len(requirements) > 5:
            return "High-value opportunity requiring immediate attention and dedicated resources"
        elif urgency == 'high':
            return "Time-sensitive opportunity with good potential for quick conversion"
        elif len(requirements) > 10:
            return "Complex project with significant revenue potential"
        else:
            return "Standard quotation request with moderate business potential"
    
    def _competitive_analysis(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Perform competitive analysis"""
        return {
            'market_position': 'Standard business opportunity - analyze competitive landscape',
            'competitive_advantage': 'Assess unique value proposition and capabilities',
            'price_sensitivity': 'medium'
        }
    
    def _response_strategy(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Determine response strategy"""
        urgency = quotation_details.get('urgency_level', 'unknown')
        
        if urgency == 'high':
            return {
                'priority': 'immediate',
                'approach': 'Expedited review with dedicated resources',
                'timeline': 'Response within 24-48 hours'
            }
        elif urgency == 'medium':
            return {
                'priority': 'standard',
                'approach': 'Thorough analysis with standard workflow',
                'timeline': 'Response within 3-5 business days'
            }
        else:
            return {
                'priority': 'deferred',
                'approach': 'Standard analysis with longer response timeline',
                'timeline': 'Response within 1-2 weeks'
            }
    
    def _common_analysis(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Add common analysis components regardless of method"""
        # Determine which AI provider was used
        if Config.AI_PROVIDER == 'gemini' and self.gemini_available:
            processing_method = 'gemini'
        elif Config.AI_PROVIDER == 'openai' and self.openai_available:
            processing_method = 'openai'
        elif self.gemini_available:
            processing_method = 'gemini'
        elif self.openai_available:
            processing_method = 'openai'
        else:
            processing_method = 'rule_based'
            
        return {
            'processing_method': processing_method,
            'analyzed_at': datetime.now().isoformat(),
            'email_id': email_data.get('message_id', ''),
            'subject': email_data.get('subject', ''),
            'sender': email_data.get('sender', '')
        }
    
    def _fallback_analysis(self, email_data: Dict, quotation_details: Dict) -> Dict:
        """Minimal fallback analysis"""
        return {
            'summary': 'Quotation analysis completed with limited processing',
            'key_insights': ['Manual review recommended'],
            'risk_assessment': {'overall_risk': 'unknown'},
            'recommendations': ['Detailed manual analysis required'],
            'action_items': ['Review email content manually'],
            'confidence_score': 0.3,
            'processing_method': 'fallback'
        }