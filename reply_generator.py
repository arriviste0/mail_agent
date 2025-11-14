"""
Automated Reply Generator
Generates professional temporary replies to quotation emails
"""
import logging
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import re
from config import Config

class ReplyGenerator:
    """Generates AI-powered automated replies for all email types"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # AI-enhanced reply templates for different email types
        self.templates = {
            'enquiry': self._get_enquiry_template(),
            'quotation': self._get_quotation_template(),
            'meeting': self._get_meeting_template(),
            'support': self._get_support_template(),
            'complaint': self._get_complaint_template(),
            'standard': self._get_standard_template(),
            'urgent': self._get_urgent_template(),
            'complex': self._get_complex_template(),
            'simple': self._get_simple_template()
        }
        
        # Confidence thresholds for different actions
        self.confidence_thresholds = {
            'auto_reply_high': 0.8,    # Generate detailed AI response
            'ask_questions': 0.6,      # Ask clarifying questions
            'basic_acknowledgment': 0.4, # Send basic acknowledgment
            'manual_review': 0.2       # Flag for manual review
        }
        
        # AI response strategies
        self.response_strategies = {
            'high_confidence': 'detailed_ai_response',
            'medium_confidence': 'ai_response_with_questions',
            'low_confidence': 'clarifying_questions',
            'very_low_confidence': 'basic_acknowledgment'
        }
    
    def generate_ai_reply(self, email_data: Dict, classification: Dict, details: Dict) -> Dict:
        """Generate AI-powered automatic reply based on email classification and confidence"""
        try:
            email_type = classification.get('primary_classification', 'unknown')
            confidence = classification.get('confidence', 0)
            
            # Determine response strategy based on confidence
            strategy = self._determine_response_strategy(confidence)
            
            # Generate AI-powered reply
            reply = self._generate_intelligent_reply(email_data, email_type, confidence, strategy, details)
            
            self.logger.info(f"Generated {strategy} reply for {email_type} email (confidence: {confidence:.1%})")
            return reply
            
        except Exception as e:
            self.logger.error(f"Error generating AI reply: {e}")
            return self._generate_fallback_reply(email_data)
    
    def _determine_response_strategy(self, confidence: float) -> str:
        """Determine response strategy based on confidence level"""
        if confidence >= self.confidence_thresholds['auto_reply_high']:
            return self.response_strategies['high_confidence']
        elif confidence >= self.confidence_thresholds['ask_questions']:
            return self.response_strategies['medium_confidence']
        elif confidence >= self.confidence_thresholds['basic_acknowledgment']:
            return self.response_strategies['low_confidence']
        else:
            return self.response_strategies['very_low_confidence']
    
    def _generate_intelligent_reply(self, email_data: Dict, email_type: str, confidence: float, strategy: str, details: Dict) -> Dict:
        """Generate intelligent reply based on strategy"""
        sender_name = self._extract_sender_name(email_data.get('sender', '')) or "Valued Customer"
        
        if strategy == 'detailed_ai_response':
            return self._generate_detailed_ai_response(email_data, email_type, sender_name, details)
        elif strategy == 'ai_response_with_questions':
            return self._generate_response_with_questions(email_data, email_type, sender_name, confidence, details)
        elif strategy == 'clarifying_questions':
            return self._generate_clarifying_questions(email_data, email_type, sender_name, details)
        else:  # basic_acknowledgment
            return self._generate_basic_acknowledgment(email_data, email_type, sender_name)
    
    def _generate_detailed_ai_response(self, email_data: Dict, email_type: str, sender_name: str, details: Dict) -> Dict:
        """Generate detailed AI response for high confidence scenarios"""
        subject = email_data.get('subject', '')
        body = email_data.get('body', '')
        
        # Use AI to generate personalized response based on email type
        ai_response_content = self._generate_ai_content(email_type, body, details, sender_name)
        
        reply = {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"{Config.REPLY_SUBJECT_PREFIX}: Re: {subject}",
            'body': ai_response_content,
            'template_used': f'ai_detailed_{email_type}',
            'ai_powered': True,
            'confidence_level': 'high',
            'clarifying_questions': [],
            'generated_at': datetime.now().isoformat(),
            'status': 'ready_to_send'
        }
        
        return reply
    
    def _generate_response_with_questions(self, email_data: Dict, email_type: str, sender_name: str, confidence: float, details: Dict) -> Dict:
        """Generate response with AI-powered clarifying questions"""
        subject = email_data.get('subject', '')
        body = email_data.get('body', '')
        
        # Generate AI content with built-in questions
        ai_response_content, questions = self._generate_ai_content_with_questions(email_type, body, details, sender_name, confidence)
        
        reply = {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"{Config.REPLY_SUBJECT_PREFIX}: Re: {subject}",
            'body': ai_response_content,
            'template_used': f'ai_response_questions_{email_type}',
            'ai_powered': True,
            'confidence_level': 'medium',
            'clarifying_questions': questions,
            'generated_at': datetime.now().isoformat(),
            'status': 'ready_to_send'
        }
        
        return reply
    
    def _generate_clarifying_questions(self, email_data: Dict, email_type: str, sender_name: str, details: Dict) -> Dict:
        """Generate response focused on asking clarifying questions"""
        subject = email_data.get('subject', '')
        
        questions = self._generate_intelligent_questions(email_type, details)
        
        body = f"""Dear {sender_name},

Thank you for your email regarding "{subject}".

I'm reviewing your message and would like to ensure I provide you with the most relevant and helpful response. To better assist you, could you please clarify a few details?

{self._format_questions(questions)}

Once I have these details, I'll be able to give you a comprehensive response tailored to your specific needs.

Best regards,
{Config.COMPANY_NAME}
{Config.CONTACT_INFO}

---
This is an AI-powered response to ensure accurate assistance.
"""
        
        reply = {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"{Config.REPLY_SUBJECT_PREFIX}: Re: {subject}",
            'body': body,
            'template_used': f'ai_questions_{email_type}',
            'ai_powered': True,
            'confidence_level': 'low',
            'clarifying_questions': questions,
            'generated_at': datetime.now().isoformat(),
            'status': 'ready_to_send'
        }
        
        return reply
    
    def _generate_basic_acknowledgment(self, email_data: Dict, email_type: str, sender_name: str) -> Dict:
        """Generate basic acknowledgment for very low confidence"""
        subject = email_data.get('subject', '')
        
        body = f"""Dear {sender_name},

Thank you for your email regarding "{subject}".

We have received your message and our AI system is processing it for immediate response. You can expect a personalized response within 10 minutes.

If your matter is urgent, please feel free to contact us directly at {Config.CONTACT_INFO}.

We appreciate your patience and will respond promptly.

Best regards,
{Config.COMPANY_NAME}

---
Automated acknowledgment from our AI system.
"""
        
        reply = {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"{Config.REPLY_SUBJECT_PREFIX}: Re: {subject}",
            'body': body,
            'template_used': f'ai_basic_{email_type}',
            'ai_powered': True,
            'confidence_level': 'very_low',
            'clarifying_questions': [],
            'generated_at': datetime.now().isoformat(),
            'status': 'ready_to_send'
        }
        
        return reply
    
    def _generate_ai_content(self, email_type: str, email_body: str, details: Dict, sender_name: str) -> str:
        """Generate AI content (simulating Gemini-like response)"""
        # This would integrate with actual AI service like Gemini
        # For now, using intelligent template-based generation
        
        priority = details.get('processing_priority', 'normal').lower()
        urgency = details.get('urgency_level', 'low').lower()
        suggested_actions = details.get('suggested_actions', [])
        
        response_time = self._get_response_time(priority, urgency)
        
        template = self.templates.get(email_type, self._get_standard_template())
        
        # Enhanced with AI-like personalization
        content = f"""Dear {sender_name},

Thank you for contacting us regarding your email about this matter.

Based on my initial analysis of your message, I can see this is related to {email_type} and has been processed by our AI system with the following assessment:

Priority Level: {priority.upper()}
Urgency: {urgency.upper()}
Expected Response: {response_time}

I've identified these key points from your message:
{self._extract_key_points(email_body, email_type)}

Next Steps:
{chr(10).join(f'• {action}' for action in suggested_actions[:3])}

I will ensure this is handled promptly and professionally. If you have any additional details or requirements, please don't hesitate to include them in your response.

Best regards,
{Config.COMPANY_NAME}
{Config.CONTACT_INFO}

---
This response was generated using AI to provide personalized assistance.
"""
        
        return content
    
    def _generate_ai_content_with_questions(self, email_type: str, email_body: str, details: Dict, sender_name: str, confidence: float) -> tuple:
        """Generate AI content with integrated questions"""
        questions = self._generate_intelligent_questions(email_type, details)
        
        base_content = self._generate_ai_content(email_type, email_body, details, sender_name)
        
        # Add questions section
        questions_section = f"""

To provide you with the most accurate and helpful response, I have a few questions:

{self._format_questions(questions)}

These details will help me tailor my response specifically to your needs.
"""
        
        return base_content + questions_section, questions
    
    def _generate_intelligent_questions(self, email_type: str, details: Dict) -> List[str]:
        """Generate intelligent clarifying questions based on email type"""
        questions_map = {
            'enquiry': [
                "What specific aspects of our services are you most interested in?",
                "What is your timeline for implementation?",
                "Do you have any specific requirements or constraints we should know about?"
            ],
            'quotation': [
                "What is your budget range for this project?",
                "When do you need the quotation by?",
                "Are there any specific features or requirements that are critical?"
            ],
            'meeting': [
                "What is the preferred meeting format (in-person, virtual, or phone)?",
                "What specific topics would you like to discuss?",
                "What times work best for your schedule?"
            ],
            'support': [
                "What exactly are you experiencing?",
                "When did this issue start?",
                "Have you tried any troubleshooting steps already?"
            ],
            'complaint': [
                "Could you provide more details about your experience?",
                "What would you like us to do to resolve this?",
                "When did this issue occur?"
            ]
        }
        
        return questions_map.get(email_type, ["Could you provide more specific details about your request?"])
    
    def _extract_key_points(self, email_body: str, email_type: str) -> str:
        """Extract key points from email body using AI-like processing"""
        # Simulate AI analysis - in real implementation, this would use actual AI
        sentences = email_body.split('.')
        key_sentences = []
        
        # Simple keyword-based extraction
        for sentence in sentences[:5]:  # Take first few sentences
            sentence = sentence.strip()
            if len(sentence) > 20:  # Filter out very short sentences
                key_sentences.append(f"• {sentence[:100]}...")
        
        return '\n'.join(key_sentences[:3]) if key_sentences else "• Processing your specific requirements"
    
    def _format_questions(self, questions: List[str]) -> str:
        """Format questions for email response"""
        return '\n'.join(f"{i+1}. {q}" for i, q in enumerate(questions))
    
    def _get_response_time(self, priority: str, urgency: str) -> str:
        """Determine response time based on priority and urgency"""
        if urgency == 'high':
            return "5 minutes"
        elif priority == 'high':
            return "7 minutes"
        elif urgency == 'medium':
            return "8 minutes"
        else:
            return "10 minutes"

    def generate_reply(self, email_data: Dict, analysis: Dict, quotation_details: Dict) -> Dict:
        """Legacy method for backward compatibility"""
        try:
            # Use new AI-powered method with classification
            classification = analysis.get('classification', {})
            if not classification:
                # Fallback for legacy usage
                return self._generate_fallback_reply(email_data)
            
            email_type = classification.get('primary_classification', 'quotation')
            confidence = classification.get('confidence', 0)
            details = analysis.get('details', quotation_details)
            
            return self.generate_ai_reply(email_data, classification, details)
            
        except Exception as e:
            self.logger.error(f"Error generating reply: {e}")
            return self._generate_fallback_reply(email_data)
    
    def _select_template(self, analysis: Dict, quotation_details: Dict) -> str:
        """Select appropriate reply template based on analysis"""
        urgency = quotation_details.get('urgency_level', 'low')
        
        # High urgency gets urgent template
        if urgency == 'high':
            return 'urgent'
        
        # Check complexity
        requirements = quotation_details.get('requirements', [])
        if len(requirements) > 8:
            return 'complex'
        elif len(requirements) < 2:
            return 'simple'
        
        # Default to standard
        return 'standard'
    
    def _get_enquiry_template(self) -> str:
        """AI-powered enquiry response template"""
        return """
Dear {sender_name},

Thank you for your inquiry! I received your email about {subject} and am excited to learn more about your interest in our services.

Based on my initial AI analysis, I can see this is a great opportunity to provide you with valuable information. I understand you're looking for information about our offerings, and I'd love to help you understand how we can best assist you.

Key Points I've Identified:
{key_points}

To provide you with the most relevant information, I have a few questions:
{questions}

Expected Response Time: {response_time}
Reference: {reference_number}

I look forward to providing you with detailed information that meets your specific needs.

Best regards,
{company_name}
{contact_info}

---
AI-powered response for personalized assistance
"""
    
    def _get_quotation_template(self) -> str:
        """AI-powered quotation response template"""
        return """
Dear {sender_name},

Thank you for your quotation request regarding "{subject}".

I have carefully analyzed your requirements using our AI system. This is a promising business opportunity that I want to address promptly and professionally.

Initial Assessment:
• Your request has been processed and assigned reference number {reference_number}
• Priority level determined: {priority_level}
• AI analysis completed for optimal response strategy

Key Requirements Identified:
{requirements_summary}

Next Steps:
{action_items}

Timeline: {response_time}

I will prepare a comprehensive quotation that addresses all your specified requirements. For any urgent matters, please feel free to contact me directly.

Best regards,
{company_name}
{contact_info}

---
AI-analyzed quotation request - professional response in progress
"""
    
    def _get_meeting_template(self) -> str:
        """AI-powered meeting request response template"""
        return """
Dear {sender_name},

Thank you for your meeting request regarding "{subject}".

I appreciate your interest in scheduling a discussion with our team. Based on my analysis of your email, this appears to be a {meeting_type} meeting that could be very productive.

Meeting Details:
• Purpose: {meeting_purpose}
• Proposed Format: {format_preference}
• Priority: {priority_level}

I have reviewed your availability suggestions and would like to confirm a meeting time. Here are some options that work well with our schedule:

{time_options}

To make our meeting as productive as possible, please let me know:
{questions}

Meeting Preparation:
{preparation_items}

Reference: {reference_number}

I look forward to our discussion and exploring how we can work together.

Best regards,
{company_name}
{contact_info}

---
AI-processed meeting request - scheduling confirmation pending
"""
    
    def _get_support_template(self) -> str:
        """AI-powered support request response template"""
        return """
Dear {sender_name},

Thank you for contacting us regarding "{subject}".

I understand you're experiencing an issue, and I want to help resolve this as quickly as possible. I've analyzed your description using our AI system and want to provide immediate assistance.

Issue Analysis:
• Issue Type: {issue_category}
• Urgency Level: {urgency_level}
• Priority Assignment: {priority_level}

Immediate Actions I'm Taking:
{immediate_actions}

To provide the best solution, I need a few more details:
{questions}

Expected Resolution Time: {response_time}
Reference: {reference_number}

I'll continue monitoring this issue and will follow up with you until it's fully resolved.

Best regards,
{company_name}
{contact_info}

---
AI-analyzed support request - priority handling activated
"""
    
    def _get_complaint_template(self) -> str:
        """AI-powered complaint response template"""
        return """
Dear {sender_name},

Thank you for taking the time to share your concerns regarding "{subject}".

I sincerely apologize for any inconvenience you've experienced. Your feedback is extremely valuable to us, and I want to ensure this issue is resolved to your satisfaction.

Issue Assessment:
• Complaint Category: {complaint_category}
• Severity Level: {severity_level}
• Resolution Priority: {priority_level}

Immediate Actions:
{immediate_actions}

I am personally committed to resolving this matter and will:
{resolution_steps}

To better understand the situation and provide an appropriate solution, I need some additional information:
{questions}

Expected Resolution: {response_time}
Reference: {reference_number}

I will follow up with you regularly until this is completely resolved.

Sincerely,
{company_name}
{contact_info}

---
AI-handled complaint - immediate escalation and resolution in progress
"""
    
    def _get_standard_template(self) -> str:
        """Standard professional reply template"""
        return """
Dear {sender_name},

Thank you for your email regarding "{subject}".

We have received your inquiry and our AI system has performed an initial analysis. Your request has been logged in our system and assigned reference number {reference_number}.

Our team will review the details and provide you with a comprehensive response within {response_timeframe}. We appreciate your interest in our services and look forward to potentially working with you.

What to expect next:
• Detailed review of your requirements
• Internal team consultation if needed
• Tailored proposal or quotation preparation
• Direct communication with our sales team

If you have any immediate questions or need to provide additional information, please feel free to contact us directly.

Best regards,
{company_name}
{contact_info}

---
This is an automated acknowledgment from our AI system. You will receive a personalized response from our team shortly.
"""
    
    def _get_urgent_template(self) -> str:
        """Urgent priority reply template"""
        return """
Dear {sender_name},

Thank you for your urgent quotation request regarding {subject}.

We have received your inquiry and understand the time-sensitive nature of your request. Our AI system has flagged this as high priority and our team has been notified immediately.

Reference Number: {reference_number}
Priority Level: HIGH

Our team will prioritize your request and aim to provide an initial response within {urgent_response_timeframe}. For urgent matters, please feel free to contact us directly using the information provided below.

We appreciate your confidence in our services and will work diligently to meet your timeline requirements.

Best regards,
{sender_name}
{company_name}
{contact_info}

---
This is an automated high-priority acknowledgment from our AI system. You will receive a prompt response from our team.
"""
    
    def _get_complex_template(self) -> str:
        """Complex requirements reply template"""
        return """
Dear {sender_name},

Thank you for your detailed quotation request regarding {subject}.

We have received your comprehensive inquiry and our AI system has identified multiple requirements that require detailed analysis. Your request has been assigned reference number {reference_number}.

Initial Assessment:
• Multiple requirements detected: {requirements_count}
• Complexity level: High
• Specialized analysis required

Our team will conduct a thorough review involving:
• Technical requirements assessment
• Resource availability evaluation
• Competitive proposal preparation
• Timeline and feasibility analysis

Expected response timeframe: {complex_response_timeframe}

We appreciate the detailed information you've provided and will ensure all aspects are carefully considered in our response.

Best regards,
{sender_name}
{company_name}
{contact_info}

---
This is an automated acknowledgment from our AI system. Complex inquiries require detailed analysis - you will receive a comprehensive response from our team.
"""
    
    def _get_simple_template(self) -> str:
        """Simple/standard reply template"""
        return """
Dear {sender_name},

Thank you for your quotation request regarding "{subject}".

We have received your inquiry (Reference: {reference_number}) and our AI system has processed it for review. Our team will analyze your requirements and respond with appropriate pricing and proposal details.

Expected response time: {simple_response_timeframe}

We appreciate your interest in our services and look forward to the opportunity to provide you with a competitive quotation.

Best regards,
{sender_name}
{company_name}
{contact_info}

---
Automated acknowledgment from our AI system - personalized response coming soon.
"""
    
    def _build_reply_content(self, email_data: Dict, analysis: Dict, quotation_details: Dict, template_type: str) -> str:
        """Build personalized reply content"""
        try:
            template = self.templates[template_type]
            
            # Extract sender name
            sender_name = self._extract_sender_name(email_data.get('sender', ''))
            if not sender_name:
                sender_name = "Valued Customer"
            
            # Generate reference number
            reference_number = self._generate_reference_number(email_data)
            
            # Determine response timeframes based on urgency
            urgency = quotation_details.get('urgency_level', 'low')
            if urgency == 'high':
                response_timeframe = "5-7 minutes"
                urgent_response_timeframe = "3-5 minutes"
                complex_response_timeframe = "8-10 minutes"
            elif urgency == 'medium':
                response_timeframe = "7-8 minutes"
                urgent_response_timeframe = "5-7 minutes"
                complex_response_timeframe = "9-10 minutes"
            else:
                response_timeframe = "8-10 minutes"
                urgent_response_timeframe = "7-9 minutes"
                complex_response_timeframe = "10 minutes"
            
            simple_response_timeframe = "8-10 minutes"
            
            # Fill template placeholders
            content = template.format(
                sender_name=sender_name,
                subject=email_data.get('subject', 'your request'),
                reference_number=reference_number,
                response_timeframe=response_timeframe,
                urgent_response_timeframe=urgent_response_timeframe,
                complex_response_timeframe=complex_response_timeframe,
                simple_response_timeframe=simple_response_timeframe,
                requirements_count=len(quotation_details.get('requirements', [])),
                company_name=Config.COMPANY_NAME,
                contact_info=Config.CONTACT_INFO
            )
            
            return content.strip()
            
        except Exception as e:
            self.logger.error(f"Error building reply content: {e}")
            return self._get_fallback_content(email_data)
    
    def _build_reply_subject(self, original_subject: str) -> str:
        """Build reply subject line"""
        # Clean original subject
        if original_subject.startswith('Re:'):
            clean_subject = original_subject[4:].strip()
        elif original_subject.startswith('Fwd:'):
            clean_subject = original_subject[4:].strip()
        else:
            clean_subject = original_subject
        
        # Add AI agent prefix
        prefix = Config.REPLY_SUBJECT_PREFIX
        return f"{prefix}: Re: {clean_subject}"
    
    def _extract_sender_name(self, sender_info: str) -> str:
        """Extract sender name from email headers"""
        try:
            # Try to extract name before email address
            if '<' in sender_info and '>' in sender_info:
                name_part = sender_info.split('<')[0].strip()
                if name_part and not name_part.startswith('"'):
                    return name_part.strip('"').strip()
            
            # Try to extract from email username
            email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
            matches = re.findall(email_pattern, sender_info)
            if matches:
                email = matches[0]
                username = email.split('@')[0]
                # Convert common patterns
                username = username.replace('.', ' ').replace('_', ' ')
                return username.title()
            
            return ""
            
        except Exception as e:
            self.logger.error(f"Error extracting sender name: {e}")
            return ""
    
    def _generate_reference_number(self, email_data: Dict) -> str:
        """Generate unique reference number for tracking"""
        import hashlib
        
        # Create hash from email data
        email_content = f"{email_data.get('sender', '')}{email_data.get('subject', '')}{email_data.get('date', '')}"
        hash_object = hashlib.md5(email_content.encode())
        short_hash = hash_object.hexdigest()[:8].upper()
        
        # Add timestamp component
        timestamp = datetime.now().strftime("%Y%m%d")
        
        return f"AI{timestamp}{short_hash}"
    
    def _get_fallback_content(self, email_data: Dict) -> str:
        """Generate minimal fallback content"""
        sender_name = self._extract_sender_name(email_data.get('sender', '')) or "Valued Customer"
        
        return f"""
Dear {sender_name},

Thank you for your inquiry. We have received your email and will review it promptly.

Our AI system will respond to you within 10 minutes with appropriate information regarding your request.

Best regards,
{Config.COMPANY_NAME}
{Config.CONTACT_INFO}

---
This is an automated reply from our AI system.
"""
    
    def _generate_fallback_reply(self, email_data: Dict) -> Dict:
        """Generate minimal fallback reply"""
        return {
            'to_email': email_data.get('sender_email', ''),
            'subject': f"{Config.REPLY_SUBJECT_PREFIX}: Re: {email_data.get('subject', 'your request')}",
            'body': self._get_fallback_content(email_data),
            'template_used': 'fallback',
            'urgency_adjusted': False,
            'generated_at': datetime.now().isoformat(),
            'status': 'ready_to_send'
        }
    
    def customize_reply(self, base_reply: Dict, customizations: Dict) -> Dict:
        """Customize reply based on specific requirements"""
        try:
            customized_reply = base_reply.copy()
            
            # Apply customizations
            if 'additional_message' in customizations:
                additional = customizations['additional_message']
                customized_reply['body'] += f"\n\nAdditional Note:\n{additional}"
            
            if 'custom_timeline' in customizations:
                customized_reply['body'] = customized_reply['body'].replace(
                    'Expected response time:', f'Special timeline: {customizations["custom_timeline"]}'
                )
            
            if 'priority_boost' in customizations and customizations['priority_boost']:
                # Add priority indication
                customized_reply['subject'] = f"[PRIORITY] {customized_reply['subject']}"
                customized_reply['body'] = customized_reply['body'].replace(
                    'Reference Number:', 'Reference Number: [HIGH PRIORITY]'
                )
            
            return customized_reply
            
        except Exception as e:
            self.logger.error(f"Error customizing reply: {e}")
            return base_reply
    
    def validate_reply(self, reply: Dict) -> List[str]:
        """Validate reply before sending"""
        errors = []
        
        if not reply.get('to_email'):
            errors.append("Recipient email address missing")
        
        if not reply.get('subject'):
            errors.append("Subject line missing")
        
        if not reply.get('body'):
            errors.append("Email body missing")
        
        if not reply['to_email'] or '@' not in reply['to_email']:
            errors.append("Invalid email format")
        
        if len(reply['body']) > 10000:  # 10KB limit
            errors.append("Email body too long")
        
        return errors
    
    def preview_reply(self, reply: Dict) -> str:
        """Generate preview of reply for debugging"""
        preview = f"""
REPLY PREVIEW
=============
To: {reply.get('to_email', 'N/A')}
Subject: {reply.get('subject', 'N/A')}
Template: {reply.get('template_used', 'N/A')}
Generated: {reply.get('generated_at', 'N/A')}
Status: {reply.get('status', 'N/A')}

BODY:
-----
{reply.get('body', 'N/A')}
"""
        return preview