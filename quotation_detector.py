"""
Email Classification System
Classifies emails into multiple categories: Quotation, Enquiry, Meeting, Support, Complaint, etc.
"""
import re
from typing import List, Dict, Optional, Tuple
from datetime import datetime
import logging
from config import Config

class EmailClassifier:
    """Classifies emails into multiple categories"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
        # Email type definitions
        self.email_types = {
            'quotation': {
                'keywords': {
                    'subject': [
                        'quotation', 'quote', 'rfq', 'rfp', 'proposal', 'price', 'pricing',
                        'estimate', 'bid', 'tender', 'offer', 'cost', 'budget', 'quote request',
                        'request for quotation', 'request for proposal', 'price quote', 'cost estimate',
                        'invitation to bid', 'itb', 'rft', 'solicitation', 'commercial proposal',
                        'pricing request', 'quote us', 'provide quote', 'send quotation'
                    ],
                    'content': [
                        'please provide', 'quote', 'quotation', 'price', 'cost', 'estimate',
                        'proposal', 'bid', 'tender', 'offer', 'budget', 'rfq', 'rfp',
                        'invitation', 'solicitation', 'procurement', 'purchase', 'buy',
                        'requirement', 'specification', 'scope', 'terms', 'conditions',
                        'send us quote', 'provide pricing', 'need estimate', 'want quotation'
                    ]
                },
                'confidence_threshold': 0.6
            },
            'enquiry': {
                'keywords': {
                    'subject': [
                        'enquiry', 'inquiry', 'question', 'ask', 'information', 'details',
                        'looking for', 'need help', 'curious', 'wondering', 'find out',
                        'looking to', 'search', 'find', 'discover', 'learn about',
                        'tell me', 'let me know', 'ai agent', 'automation', 'solution',
                        'interested', 'capabilities', 'features', 'services', 'offerings',
                        'marketing agency', 'implementing', 'timeline'
                    ],
                    'content': [
                        'would like to know', 'can you tell', 'are you', 'do you offer',
                        'what is', 'how do', 'looking for', 'interested in',
                        'tell me about', 'let me know about', 'curious about',
                        'find out about', 'learn more', 'more details', 'additional info',
                        'would like information', 'require details', 'need information',
                        'want to know', 'can you explain', 'tell me more', 'give me details',
                        'looking for information', 'seeking details', 'researching'
                    ]
                },
                'confidence_threshold': 0.3  # Lowered from 0.5
            },
            'meeting': {
                'keywords': {
                    'subject': [
                        'meeting', 'call', 'discussion', 'appointment', 'schedule',
                        'arrange', 'convene', 'sync', 'review', 'demo', 'presentation',
                        'consultation', 'interview', 'conversation', 'chat', 'talk',
                        'conference', 'session', 'discussion', 'briefing'
                    ],
                    'content': [
                        'schedule a meeting', 'arrange a call', 'organize a call',
                        'convene for', 'discuss', 'arrange appointment', 'set up meeting',
                        'would like to meet', 'arrange a time', 'book a slot',
                        'schedule time', 'arrange discussion', 'convene meeting',
                        'organize meeting', 'arrange call', 'schedule appointment',
                        'available for', 'would love to', 'can we meet', 'let us discuss'
                    ]
                },
                'confidence_threshold': 0.25  # Lowered from 0.5
            },
            'support': {
                'keywords': {
                    'subject': [
                        'help', 'support', 'issue', 'problem', 'error', 'bug', 'trouble',
                        'difficulty', 'stuck', 'confused', 'assistance', 'maintenance',
                        'fix', 'repair', 'broken', 'not working', 'malfunction',
                        'urgent', 'asap', 'down', 'crash', 'freeze'
                    ],
                    'content': [
                        'need help', 'not working', 'having trouble', 'error message',
                        'stuck on', 'problem with', 'issue with', 'broken',
                        'malfunction', 'down', 'cannot', 'unable to', 'help with',
                        'support with', 'assistance with', 'resolve issue', 'fix problem',
                        'urgent', 'asap', 'crashed', 'frozen', 'failing', 'stopped working'
                    ]
                },
                'confidence_threshold': 0.25  # Lowered from 0.5
            },
            'complaint': {
                'keywords': {
                    'subject': [
                        'complaint', 'unsatisfied', 'poor service', 'bad experience',
                        'dissatisfied', 'frustrated', 'disappointed', 'concerned',
                        'quality issue', 'service issue', 'not happy', 'problem',
                        'issue', 'trouble', 'displeased'
                    ],
                    'content': [
                        'very disappointed', 'poor quality', 'bad service',
                        'not satisfied', 'frustrated with', 'dissatisfied',
                        'complaint about', 'quality issue', 'service issue',
                        'unhappy with', 'not happy', 'concerned about',
                        'worried about', 'issue with', 'problem with',
                        'strongly disappointed', 'extremely dissatisfied', 'very upset'
                    ]
                },
                'confidence_threshold': 0.15  # Lowered from 0.5
            }
        }
        
        self.urgency_indicators = [
            'urgent', 'asap', 'immediately', 'deadline', 'due date', 'expires',
            'closing date', 'submission date', 'rush', 'priority', 'critical'
        ]
        
        self.amount_indicators = [
            'usd', 'dollar', 'euro', 'pound', 'cost', 'price', 'amount',
            'total', 'budget', 'estimate', 'quote', 'value', '$', '€', '£'
        ]
    
    def classify_email(self, email_data: Dict) -> Dict:
        """Classify email into categories with confidence scores"""
        try:
            subject = email_data.get('subject', '').lower()
            body = email_data.get('body', '').lower()
            sender_email = email_data.get('sender_email', '').lower()
            
            classification_results = {}
            
            # Check if email is from specific senders (if configured)
            sender_weight = 0.3 if Config.should_process_sender(sender_email) else 0
            
            # Analyze each email type
            for email_type, config in self.email_types.items():
                confidence_score = self._calculate_email_type_confidence(
                    email_data, email_type, config, sender_weight
                )
                
                classification_results[email_type] = {
                    'is_type': confidence_score >= config['confidence_threshold'],
                    'confidence': confidence_score
                }
            
            # Determine primary classification
            primary_classification = self._get_primary_classification(classification_results)
            
            result = {
                'primary_classification': primary_classification,
                'all_classifications': classification_results,
                'confidence': classification_results.get(primary_classification, {}).get('confidence', 0.0),
                'is_processable': classification_results.get(primary_classification, {}).get('is_type', False)
            }
            
            self.logger.info(f"Email classified as: {primary_classification} (confidence: {result['confidence']:.2f})")
            return result
            
        except Exception as e:
            self.logger.error(f"Error in email classification: {e}")
            return {
                'primary_classification': 'unknown',
                'all_classifications': {},
                'confidence': 0.0,
                'is_processable': False,
                'error': str(e)
            }
    
    def _calculate_email_type_confidence(self, email_data: Dict, email_type: str, config: Dict, sender_weight: float) -> float:
        """Calculate confidence score for specific email type"""
        subject = email_data.get('subject', '').lower()
        body = email_data.get('body', '').lower()
        attachments = email_data.get('attachments', [])
        
        confidence_score = sender_weight
        
        # Check subject keywords (increased weight to 0.5)
        subject_keywords = config['keywords'].get('subject', [])
        subject_score = self._calculate_keyword_score(subject, subject_keywords)
        confidence_score += subject_score * 0.5
        
        # Check content keywords (increased weight to 0.4)
        content_keywords = config['keywords'].get('content', [])
        content_score = self._calculate_keyword_score(body, content_keywords)
        confidence_score += content_score * 0.4
        
        # Bonus for detailed content (emails with more content are more likely to be legitimate)
        if len(body) > 100:
            confidence_score += 0.1
        if len(body) > 300:
            confidence_score += 0.1
        
        # Check attachments for type-specific patterns
        attachment_score = self._analyze_attachments_by_type(attachments, email_type)
        confidence_score += attachment_score * 0.1
        
        # Check metadata (increased weight to 0.2)
        metadata_score = self._analyze_metadata(email_data, email_type)
        confidence_score += metadata_score * 0.2
        
        return min(confidence_score, 1.0)
    
    def _calculate_keyword_score(self, text: str, keywords: List[str]) -> float:
        """Calculate keyword score for text with improved scoring"""
        if not text:
            return 0.0
        
        score = 0.0
        text_lower = text.lower()
        
        # Give higher scores for matches (0.3 per keyword instead of 0.2)
        for keyword in keywords:
            if keyword in text_lower:
                score += 0.3
        
        # Bonus for multiple keyword matches
        matches = sum(1 for keyword in keywords if keyword in text_lower)
        if matches > 3:
            score += 0.2  # Bonus for many matches
        
        return min(score, 1.0)
    
    def _analyze_attachments_by_type(self, attachments: List[Dict], email_type: str) -> float:
        """Analyze attachments for specific email type"""
        if not attachments:
            return 0.0
        
        score = 0.0
        
        # Type-specific attachment patterns
        type_patterns = {
            'quotation': ['rfq', 'rfp', 'quotation', 'quote', 'proposal', 'specification'],
            'meeting': ['agenda', 'schedule', 'calendar', 'invitation'],
            'support': ['screenshot', 'error', 'log', 'diagnostic'],
            'complaint': ['evidence', 'photo', 'screenshot', 'documentation']
        }
        
        patterns = type_patterns.get(email_type, [])
        
        for attachment in attachments:
            filename = attachment.get('filename', '').lower()
            
            if any(pattern in filename for pattern in patterns):
                score += 0.8
            elif any(ext in filename for ext in ['.pdf', '.doc', '.docx', '.xls', '.xlsx']):
                score += 0.3
        
        return min(score, 1.0)
    
    def _analyze_metadata(self, email_data: Dict, email_type: str) -> float:
        """Analyze email metadata for additional signals"""
        score = 0.0
        
        sender = email_data.get('sender', '')
        
        # Business domain check
        business_domains = ['.com', '.org', '.co', '.net', '.inc', '.ltd']
        if any(domain in sender.lower() for domain in business_domains):
            score += 0.2
        
        # Subject line length check
        subject = email_data.get('subject', '')
        if len(subject) > 10:
            score += 0.1
        
        # Type-specific metadata
        if email_type == 'meeting':
            # Check for time-related patterns
            content = f"{subject} {email_data.get('body', '')}"
            if any(pattern in content.lower() for pattern in ['time', 'date', 'schedule', 'when']):
                score += 0.3
        
        elif email_type == 'enquiry':
            # Check for question marks
            content = f"{subject} {email_data.get('body', '')}"
            question_marks = content.count('?')
            if question_marks > 0:
                score += min(question_marks * 0.1, 0.5)
        
        return min(score, 1.0)
    
    def _get_primary_classification(self, classification_results: Dict) -> str:
        """Determine primary email classification from results"""
        if not classification_results:
            return 'unknown'
        
        # Find the classification with highest confidence
        best_match = max(
            classification_results.items(),
            key=lambda x: x[1]['confidence']
        )
        
        return best_match[0] if best_match[1]['confidence'] > 0.1 else 'unknown'  # Lowered from 0.3
    
    def is_quotation_email(self, email_data: Dict) -> Tuple[bool, float]:
        """Legacy method for backward compatibility"""
        classification = self.classify_email(email_data)
        is_quotation = classification['primary_classification'] == 'quotation'
        confidence = classification['confidence']
        
        self.logger.info(f"Quotation detection: is_quotation={is_quotation}, confidence={confidence:.2f}")
        return is_quotation, confidence
    
    def _analyze_subject(self, subject: str) -> float:
        """Analyze subject line for quotation indicators"""
        if not subject:
            return 0.0
        
        score = 0.0
        
        # Strong indicators (high score)
        strong_indicators = ['quotation', 'quote request', 'rfq', 'rfp', 'bid invitation']
        for indicator in strong_indicators:
            if indicator in subject:
                score += 0.8
        
        # Medium indicators
        medium_indicators = ['quote', 'proposal', 'price', 'estimate', 'bid']
        for indicator in medium_indicators:
            if indicator in subject:
                score += 0.5
        
        # Weak indicators
        weak_indicators = ['cost', 'pricing', 'tender', 'offer']
        for indicator in weak_indicators:
            if indicator in subject:
                score += 0.3
        
        return min(score, 1.0)
    
    def _analyze_content(self, content: str) -> float:
        """Analyze email content for quotation indicators"""
        if not content:
            return 0.0
        
        score = 0.0
        
        # Check for quotation request patterns
        request_patterns = [
            r'please\s+(provide|send|send\s+us|give)',
            r'could\s+you\s+please',
            r'we\s+request',
            r'looking\s+for\s+',
            r'need\s+a\s+',
            r'require\s+',
            r'would\s+like\s+a\s+'
        ]
        
        for pattern in request_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                score += 0.4
        
        # Check for quotation keywords
        for keyword in self.content_keywords:
            if keyword in content:
                score += 0.1
        
        # Check for urgency indicators
        for indicator in self.urgency_indicators:
            if indicator in content:
                score += 0.2
        
        # Check for amount/currency indicators
        for indicator in self.amount_indicators:
            if indicator in content:
                score += 0.2
        
        return min(score, 1.0)
    
    def _analyze_attachments(self, attachments: List[Dict]) -> float:
        """Analyze email attachments for quotation indicators"""
        if not attachments:
            return 0.0
        
        score = 0.0
        
        for attachment in attachments:
            filename = attachment.get('filename', '').lower()
            
            # Check filename for quotation indicators
            if any(indicator in filename for indicator in ['rfq', 'rfp', 'quotation', 'quote']):
                score += 0.8
            
            # Check for supported document types
            elif any(ext in filename for ext in ['.pdf', '.doc', '.docx', '.xls', '.xlsx']):
                score += 0.3
            
            # Check for common attachment names
            if any(name in filename for name in ['specification', 'requirement', 'scope']):
                score += 0.4
        
        return min(score, 1.0)
    
    def extract_quotation_details(self, email_data: Dict) -> Dict:
        """Extract detailed information from quotation email"""
        try:
            subject = email_data.get('subject', '')
            body = email_data.get('body', '')
            sender = email_data.get('sender', '')
            
            details = {
                'email_data': email_data,
                'extracted_info': {},
                'requirements': [],
                'deadlines': [],
                'contact_info': {},
                'urgency_level': 'low',
                'estimated_value': 'unknown',
                'response_required': True
            }
            
            # Extract requirements
            requirements = self._extract_requirements(body)
            details['requirements'] = requirements
            
            # Extract deadlines
            deadlines = self._extract_deadlines(body)
            details['deadlines'] = deadlines
            
            # Determine urgency level
            details['urgency_level'] = self._assess_urgency(subject, body)
            
            # Extract contact information
            details['contact_info'] = self._extract_contact_info(sender, body)
            
            # Estimate project value
            details['estimated_value'] = self._estimate_value(body)
            
            # Generate summary
            details['summary'] = self._generate_summary(email_data, requirements)
            
            return details
            
        except Exception as e:
            self.logger.error(f"Error extracting quotation details: {e}")
            return {'email_data': email_data, 'error': str(e)}
    
    def _extract_requirements(self, content: str) -> List[str]:
        """Extract requirements from email content"""
        requirements = []
        
        # Common requirement patterns
        patterns = [
            r'require\s+(.*?)(?:\.|;|\n)',
            r'need\s+(.*?)(?:\.|;|\n)',
            r'specification[s]?\s*[:\-]\s*(.*?)(?:\.|;|\n)',
            r'scope\s*[:\-]\s*(.*?)(?:\.|;|\n)',
            r'description\s*[:\-]\s*(.*?)(?:\.|;|\n)'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, content, re.IGNORECASE | re.DOTALL)
            requirements.extend([match.strip() for match in matches if match.strip()])
        
        return requirements[:10]  # Limit to top 10 requirements
    
    def _extract_deadlines(self, content: str) -> List[str]:
        """Extract deadline information from content"""
        deadlines = []
        
        # Deadline patterns
        patterns = [
            r'deadline\s*[:\-]\s*(.*?)(?:\.|;|\n)',
            r'due\s+date\s*[:\-]\s*(.*?)(?:\.|;|\n)',
            r'submission\s+date\s*[:\-]\s*(.*?)(?:\.|;|\n)',
            r'closing\s+date\s*[:\-]\s*(.*?)(?:\.|;|\n)',
            r'by\s+(\d{1,2}[\/\-]\d{1,2}[\/\-]\d{2,4})',
            r'before\s+(\w+\s+\d{1,2},?\s+\d{4})'
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            deadlines.extend([match.strip() for match in matches if match.strip()])
        
        return deadlines[:5]  # Limit to top 5 deadlines
    
    def _assess_urgency(self, subject: str, content: str) -> str:
        """Assess urgency level of the quotation"""
        urgency_score = 0
        text = f"{subject} {content}".lower()
        
        # High urgency indicators
        high_urgency = ['urgent', 'asap', 'immediately', 'rush', 'emergency']
        if any(indicator in text for indicator in high_urgency):
            urgency_score += 3
        
        # Medium urgency indicators
        medium_urgency = ['priority', 'important', 'deadline', 'due date']
        if any(indicator in text for indicator in medium_urgency):
            urgency_score += 2
        
        # Low urgency indicators
        low_urgency = ['when convenient', 'when possible', 'no rush']
        if any(indicator in text for indicator in low_urgency):
            urgency_score -= 1
        
        if urgency_score >= 3:
            return 'high'
        elif urgency_score >= 1:
            return 'medium'
        else:
            return 'low'
    
    def _extract_contact_info(self, sender: str, content: str) -> Dict:
        """Extract contact information from email"""
        contact_info = {
            'sender': sender,
            'phone': '',
            'company': '',
            'department': ''
        }
        
        # Extract phone numbers
        phone_patterns = [
            r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
            r'(\+?\d{1,3}[-.\s]?)?\d{3,4}[-.\s]?\d{3,4}[-.\s]?\d{4}'
        ]
        
        for pattern in phone_patterns:
            matches = re.findall(pattern, content)
            if matches:
                contact_info['phone'] = matches[0]
                break
        
        # Extract company name (simple heuristic)
        if '@' in sender:
            domain = sender.split('@')[1]
            if '.' in domain:
                company = domain.split('.')[0]
                contact_info['company'] = company.title()
        
        return contact_info
    
    def _estimate_value(self, content: str) -> str:
        """Estimate project value from content"""
        # Look for monetary amounts
        amount_patterns = [
            r'\$[\d,]+(?:\.\d{2})?',
            r'USD\s*[\d,]+(?:\.\d{2})?',
            r'\d+\s*(?:thousand|million|billion)\s*(?:dollars?|usd)',
            r'budget\s*[:\-]\s*\$?[\d,]+'
        ]
        
        for pattern in amount_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return match.group(0)
        
        return 'unknown'
    
    def _generate_summary(self, email_data: Dict, requirements: List[str]) -> str:
        """Generate a summary of the quotation"""
        subject = email_data.get('subject', 'No subject')
        sender = email_data.get('sender', 'Unknown sender')
        
        summary = f"Quotation request from {sender} with subject: '{subject}'"
        
        if requirements:
            summary += f". Key requirements: {len(requirements)} items identified"
        
        return summary
    
    # Missing attributes that were referenced but not defined
    @property
    def content_keywords(self):
        """Get all content keywords from all email types"""
        all_keywords = []
        for email_type_config in self.email_types.values():
            all_keywords.extend(email_type_config['keywords'].get('content', []))
        return all_keywords
    
    def extract_email_details(self, email_data: Dict, classification: Dict) -> Dict:
        """Extract detailed information based on email classification"""
        try:
            email_type = classification['primary_classification']
            details = {
                'email_type': email_type,
                'email_data': email_data,
                'extracted_info': {},
                'requirements': [],
                'deadlines': [],
                'contact_info': {},
                'urgency_level': 'low',
                'estimated_value': 'unknown',
                'response_required': True,
                'suggested_actions': [],
                'processing_priority': 'normal'
            }
            
            # Extract details based on email type
            if email_type == 'quotation':
                details.update(self._extract_quotation_details(email_data))
            elif email_type == 'enquiry':
                details.update(self._extract_enquiry_details(email_data))
            elif email_type == 'meeting':
                details.update(self._extract_meeting_details(email_data))
            elif email_type == 'support':
                details.update(self._extract_support_details(email_data))
            elif email_type == 'complaint':
                details.update(self._extract_complaint_details(email_data))
            
            # Common extraction for all types
            details['urgency_level'] = self._assess_urgency(email_data.get('subject', ''), email_data.get('body', ''))
            details['contact_info'] = self._extract_contact_info(email_data.get('sender', ''), email_data.get('body', ''))
            details['suggested_actions'] = self._get_suggested_actions(email_type)
            details['processing_priority'] = self._calculate_priority(email_type, details['urgency_level'])
            
            return details
            
        except Exception as e:
            self.logger.error(f"Error extracting email details: {e}")
            return {'email_data': email_data, 'error': str(e)}
    
    def _extract_quotation_details(self, email_data: Dict) -> Dict:
        """Extract quotation-specific details"""
        return {
            'requirements': self._extract_requirements(email_data.get('body', '')),
            'deadlines': self._extract_deadlines(email_data.get('body', '')),
            'estimated_value': self._estimate_value(email_data.get('body', '')),
            'response_required': True
        }
    
    def _extract_enquiry_details(self, email_data: Dict) -> Dict:
        """Extract enquiry-specific details"""
        body = email_data.get('body', '')
        
        return {
            'questions': self._extract_questions(body),
            'topics': self._extract_topics(body),
            'interest_level': self._assess_interest_level(body),
            'response_required': True
        }
    
    def _extract_meeting_details(self, email_data: Dict) -> Dict:
        """Extract meeting-specific details"""
        body = email_data.get('body', '')
        
        return {
            'meeting_purpose': self._extract_meeting_purpose(body),
            'proposed_times': self._extract_meeting_times(body),
            'participants': self._extract_participants(body, email_data.get('sender', '')),
            'meeting_type': self._determine_meeting_type(body),
            'response_required': True
        }
    
    def _extract_support_details(self, email_data: Dict) -> Dict:
        """Extract support-specific details"""
        body = email_data.get('body', '')
        
        return {
            'issue_description': self._extract_issue_description(body),
            'urgency_level': self._assess_issue_urgency(body),
            'category': self._categorize_issue(body),
            'response_required': True
        }
    
    def _extract_complaint_details(self, email_data: Dict) -> Dict:
        """Extract complaint-specific details"""
        body = email_data.get('body', '')
        
        return {
            'complaint_category': self._categorize_complaint(body),
            'severity': self._assess_complaint_severity(body),
            'resolution_needed': True,
            'follow_up_required': True
        }
    
    def _extract_questions(self, content: str) -> List[str]:
        """Extract questions from enquiry emails"""
        questions = []
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            if line.endswith('?'):
                questions.append(line)
        
        return questions[:5]  # Limit to top 5 questions
    
    def _extract_topics(self, content: str) -> List[str]:
        """Extract topics of interest from enquiry emails"""
        topics = []
        
        # Common topic indicators
        topic_patterns = [
            r'interested in\s+([^.!?]+)',
            r'looking for\s+([^.!?]+)',
            r'wondering about\s+([^.!?]+)',
            r'information about\s+([^.!?]+)',
            r'details on\s+([^.!?]+)'
        ]
        
        for pattern in topic_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            topics.extend([match.strip() for match in matches if match.strip()])
        
        return topics[:5]
    
    def _assess_interest_level(self, content: str) -> str:
        """Assess level of interest in enquiry emails"""
        high_interest = ['urgent', 'asap', 'immediately', 'priority', 'important']
        medium_interest = ['interested', 'curious', 'would like', 'looking to']
        low_interest = ['just wondering', 'might be', 'possibly', 'maybe']
        
        content_lower = content.lower()
        
        if any(phrase in content_lower for phrase in high_interest):
            return 'high'
        elif any(phrase in content_lower for phrase in medium_interest):
            return 'medium'
        elif any(phrase in content_lower for phrase in low_interest):
            return 'low'
        else:
            return 'medium'
    
    def _extract_meeting_purpose(self, content: str) -> str:
        """Extract meeting purpose from content"""
        purpose_patterns = [
            r'purpose[:\-]\s*([^\n]+)',
            r'to discuss\s+([^\n]+)',
            r'about\s+([^\n]+)',
            r'regarding\s+([^\n]+)'
        ]
        
        for pattern in purpose_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        return 'General discussion'
    
    def _extract_meeting_times(self, content: str) -> List[str]:
        """Extract proposed meeting times"""
        time_patterns = [
            r'\d{1,2}[:.]\d{2}\s*(?:am|pm)?',
            r'(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)',
            r'\d{1,2}/\d{1,2}(?:/\d{2,4})?',
            r'(?:tomorrow|today|next week|next month)'
        ]
        
        times = []
        for pattern in time_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            times.extend(matches)
        
        return times[:3]
    
    def _extract_participants(self, content: str, sender: str) -> List[str]:
        """Extract meeting participants"""
        participants = [sender]
        
        # Look for other participant mentions
        participant_patterns = [
            r'with\s+([A-Za-z\s]+?)(?:\n|and)',
            r'join\s+([A-Za-z\s]+?)(?:\n|will)',
            r'invite\s+([A-Za-z\s]+?)(?:\n|to)'
        ]
        
        for pattern in participant_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            participants.extend([match.strip() for match in matches if match.strip()])
        
        return list(set(participants))  # Remove duplicates
    
    def _determine_meeting_type(self, content: str) -> str:
        """Determine type of meeting from content"""
        content_lower = content.lower()
        
        if 'demo' in content_lower or 'demonstration' in content_lower:
            return 'demo'
        elif 'interview' in content_lower:
            return 'interview'
        elif 'presentation' in content_lower:
            return 'presentation'
        elif 'consultation' in content_lower:
            return 'consultation'
        elif 'review' in content_lower or 'sync' in content_lower:
            return 'review'
        else:
            return 'general'
    
    def _extract_issue_description(self, content: str) -> str:
        """Extract issue description from support emails"""
        issue_patterns = [
            r'issue[:\-]\s*([^\n]+)',
            r'problem[:\-]\s*([^\n]+)',
            r'error[:\-]\s*([^\n]+)',
            r'trouble[:\-]\s*([^\n]+)'
        ]
        
        for pattern in issue_patterns:
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                return match.group(1).strip()
        
        # If no structured pattern, use first paragraph
        paragraphs = content.split('\n\n')
        return paragraphs[0].strip()[:200] if paragraphs else ''
    
    def _assess_issue_urgency(self, content: str) -> str:
        """Assess urgency of support issues"""
        high_urgency = ['urgent', 'asap', 'immediately', 'critical', 'down']
        medium_urgency = ['important', 'priority', 'soon', 'quickly']
        
        content_lower = content.lower()
        
        if any(phrase in content_lower for phrase in high_urgency):
            return 'high'
        elif any(phrase in content_lower for phrase in medium_urgency):
            return 'medium'
        else:
            return 'low'
    
    def _categorize_issue(self, content: str) -> str:
        """Categorize support issues"""
        content_lower = content.lower()
        
        if 'login' in content_lower or 'password' in content_lower:
            return 'authentication'
        elif 'performance' in content_lower or 'slow' in content_lower:
            return 'performance'
        elif 'error' in content_lower or 'bug' in content_lower:
            return 'technical'
        elif 'billing' in content_lower or 'payment' in content_lower:
            return 'billing'
        else:
            return 'general'
    
    def _categorize_complaint(self, content: str) -> str:
        """Categorize complaints"""
        content_lower = content.lower()
        
        if 'service' in content_lower or 'support' in content_lower:
            return 'service'
        elif 'product' in content_lower or 'quality' in content_lower:
            return 'product'
        elif 'billing' in content_lower or 'charge' in content_lower:
            return 'billing'
        elif 'delay' in content_lower or 'late' in content_lower:
            return 'delivery'
        else:
            return 'general'
    
    def _assess_complaint_severity(self, content: str) -> str:
        """Assess severity of complaints"""
        high_severity = ['extremely', 'very disappointed', 'completely unacceptable']
        medium_severity = ['disappointed', 'unhappy', 'concerned']
        
        content_lower = content.lower()
        
        if any(phrase in content_lower for phrase in high_severity):
            return 'high'
        elif any(phrase in content_lower for phrase in medium_severity):
            return 'medium'
        else:
            return 'low'
    
    def _get_suggested_actions(self, email_type: str) -> List[str]:
        """Get suggested actions based on email type"""
        actions = {
            'quotation': [
                'Prepare detailed quotation',
                'Review requirements carefully',
                'Check competitor pricing',
                'Set realistic delivery timeline'
            ],
            'enquiry': [
                'Provide comprehensive information',
                'Highlight key benefits',
                'Schedule follow-up call if needed',
                'Send relevant case studies'
            ],
            'meeting': [
                'Confirm availability',
                'Prepare agenda',
                'Gather relevant materials',
                'Send calendar invitation'
            ],
            'support': [
                'Acknowledge issue promptly',
                'Gather additional information',
                'Provide temporary workaround if available',
                'Escalate if needed'
            ],
            'complaint': [
                'Acknowledge concern immediately',
                'Investigate issue thoroughly',
                'Provide detailed explanation',
                'Offer appropriate resolution'
            ]
        }
        
        return actions.get(email_type, ['Review email content', 'Determine appropriate response'])
    
    def _calculate_priority(self, email_type: str, urgency_level: str) -> str:
        """Calculate processing priority"""
        if urgency_level == 'high':
            return 'high'
        elif email_type in ['support', 'complaint']:
            return 'high'
        elif email_type == 'meeting':
            return 'medium'
        else:
            return 'normal'