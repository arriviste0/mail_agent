"""
Flask API Backend for Email Dashboard
Provides REST API endpoints to serve email data with classifications and summaries
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os
import logging
from datetime import datetime, timedelta
from typing import Dict, List
import re

# Import our email processing modules
from quotation_detector import EmailClassifier
from reply_generator import ReplyGenerator
from console_reporter import ConsoleReporter

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Initialize components
classifier = EmailClassifier()
reply_generator = ReplyGenerator()
reporter = ConsoleReporter()

# Global storage for processed emails
processed_emails_data = []

def load_all_historical_emails():
    """Load all email reports from the reports directory and combine them"""
    global processed_emails_data
    
    reports_dir = "reports"
    if not os.path.exists(reports_dir):
        return
    
    all_historical_emails = []
    email_id_counter = 1
    
    try:
        files = os.listdir(reports_dir)
        report_files = [f for f in files if f.endswith('.json') and f.startswith('email_agent_report_')]
        
        for file_name in report_files:
            file_path = os.path.join(reports_dir, file_name)
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    emails = data.get('emails', [])
                    
                    for email_data in emails:
                        # Transform email data to match frontend format
                        transformed_email = transform_email_data(email_data, email_id_counter, file_name)
                        if transformed_email:
                            all_historical_emails.append(transformed_email)
                            email_id_counter += 1
                            
            except Exception as e:
                print(f"Error loading {file_name}: {e}")
                continue
        
        # Sort by timestamp (newest first)
        all_historical_emails.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
        
        processed_emails_data = all_historical_emails
        print(f"Loaded {len(processed_emails_data)} historical emails from {len(report_files)} reports")
        
    except Exception as e:
        print(f"Error loading reports directory: {e}")
        processed_emails_data = []

def transform_email_data(email_data, email_id, source_file):
    """Transform email data from report format to frontend format"""
    try:
        email_info = email_data.get('email_data', {})
        classification = email_data.get('classification', {})
        details = email_data.get('details', {})
        analysis = email_data.get('analysis', {})
        reply = email_data.get('reply', {})
        
        # Extract date/timestamp
        date_str = email_info.get('date', '')
        timestamp = date_str
        if not timestamp:
            timestamp = datetime.now().isoformat()
        
        transformed_email = {
            'id': email_id,
            'subject': email_info.get('subject', ''),
            'sender': email_info.get('sender', ''),
            'sender_email': email_info.get('sender_email', ''),
            'body': email_info.get('body', ''),
            'timestamp': timestamp,
            'classification': {
                'primary_classification': classification.get('primary_classification', 'unknown'),
                'confidence': classification.get('confidence', 0.0),
                'is_processable': classification.get('is_processable', True),
                'all_classifications': classification.get('all_classifications', {})
            },
            'summary': {
                'email_type': details.get('email_type', 'unknown'),
                'urgency_level': details.get('urgency_level', 'medium'),
                'processing_priority': details.get('processing_priority', 'normal'),
                'estimated_value': details.get('estimated_value', 'unknown'),
                'meeting_purpose': details.get('meeting_purpose', ''),
                'requirements': details.get('requirements', []),
                'questions': analysis.get('key_insights', []),
                'suggested_actions': details.get('suggested_actions', []),
                'topics': [details.get('meeting_purpose', '')] if details.get('meeting_purpose') else []
            },
            'reply_status': reply.get('status', 'ready_to_send'),
            'ai_reply_generated': bool(reply.get('body')),
            'source_file': source_file,
            'processing_confidence': analysis.get('confidence_score', 0.0),
            'business_impact': analysis.get('business_impact', ''),
            'competitive_analysis': analysis.get('competitive_analysis', {}),
            'action_items': analysis.get('action_items', [])
        }
        
        return transformed_email
        
    except Exception as e:
        print(f"Error transforming email data: {e}")
        return None

def load_recent_reports():
    """Load recent email reports from the reports directory (legacy function)"""
    global processed_emails_data
    
    # Use the new function to load all historical emails
    load_all_historical_emails()

def generate_sample_emails():
    """Generate sample emails for demonstration"""
    sample_emails = [
        {
            'id': 1,
            'subject': 'Looking for AI agent solution for my marketing agency',
            'sender': 'Sarah Johnson <sarah@marketingpro.com>',
            'sender_email': 'sarah@marketingpro.com',
            'body': 'Hi, I run a digital marketing agency and we are interested in implementing AI automation solutions. We have 15 team members and are looking for automated email processing to handle client inquiries and quotations more efficiently.',
            'timestamp': '2025-11-12T15:30:00Z',
            'classification': {
                'primary_classification': 'enquiry',
                'confidence': 0.85,
                'is_processable': True,
                'all_classifications': {
                    'enquiry': {'is_type': True, 'confidence': 0.85},
                    'meeting': {'is_type': False, 'confidence': 0.45},
                    'support': {'is_type': False, 'confidence': 0.15},
                    'complaint': {'is_type': False, 'confidence': 0.05},
                    'quotation': {'is_type': False, 'confidence': 0.25}
                }
            },
            'summary': {
                'email_type': 'enquiry',
                'urgency_level': 'medium',
                'processing_priority': 'normal',
                'estimated_value': 'unknown',
                'questions': [
                    'What specific aspects of AI automation are you most interested in?',
                    'What is your timeline for implementation?',
                    'Do you have any specific requirements for email processing?'
                ],
                'topics': ['AI automation', 'digital marketing', 'email processing', 'client inquiries'],
                'interest_level': 'high',
                'suggested_actions': [
                    'Provide comprehensive information about AI automation',
                    'Highlight key benefits for marketing agencies',
                    'Schedule follow-up call if needed',
                    'Send relevant case studies'
                ]
            },
            'reply_status': 'ready_to_send',
            'ai_reply_generated': True
        },
        {
            'id': 2,
            'subject': 'Meeting request to discuss AI solutions',
            'sender': 'John Smith <manager@business.com>',
            'sender_email': 'manager@business.com',
            'body': 'Hello, I would like to schedule a meeting to discuss your AI solutions. Are you available for a call next week? We are particularly interested in email automation for our sales team.',
            'timestamp': '2025-11-12T15:25:00Z',
            'classification': {
                'primary_classification': 'meeting',
                'confidence': 0.78,
                'is_processable': True,
                'all_classifications': {
                    'meeting': {'is_type': True, 'confidence': 0.78},
                    'enquiry': {'is_type': False, 'confidence': 0.65},
                    'quotation': {'is_type': False, 'confidence': 0.35},
                    'support': {'is_type': False, 'confidence': 0.12},
                    'complaint': {'is_type': False, 'confidence': 0.08}
                }
            },
            'summary': {
                'email_type': 'meeting',
                'urgency_level': 'low',
                'processing_priority': 'medium',
                'meeting_purpose': 'Discussion about AI solutions',
                'proposed_times': ['next week', 'schedule'],
                'participants': ['John Smith <manager@business.com>'],
                'meeting_type': 'general',
                'questions': [
                    'What is the preferred meeting format (in-person, virtual, or phone)?',
                    'What specific topics would you like to discuss?',
                    'What times work best for your schedule?'
                ],
                'suggested_actions': [
                    'Confirm availability',
                    'Prepare agenda',
                    'Gather relevant materials',
                    'Send calendar invitation'
                ]
            },
            'reply_status': 'ready_to_send',
            'ai_reply_generated': True
        },
        {
            'id': 3,
            'subject': 'Request for quotation - Website Development',
            'sender': 'Mike Wilson <mike@techcompany.com>',
            'sender_email': 'mike@techcompany.com',
            'body': 'We need a quotation for developing a modern website with e-commerce functionality. Please provide pricing for both design and development phases.',
            'timestamp': '2025-11-12T15:20:00Z',
            'classification': {
                'primary_classification': 'quotation',
                'confidence': 0.92,
                'is_processable': True,
                'all_classifications': {
                    'quotation': {'is_type': True, 'confidence': 0.92},
                    'enquiry': {'is_type': False, 'confidence': 0.45},
                    'meeting': {'is_type': False, 'confidence': 0.25},
                    'support': {'is_type': False, 'confidence': 0.10},
                    'complaint': {'is_type': False, 'confidence': 0.05}
                }
            },
            'summary': {
                'email_type': 'quotation',
                'urgency_level': 'medium',
                'processing_priority': 'normal',
                'estimated_value': 'unknown',
                'requirements': [
                    'Modern website development',
                    'E-commerce functionality',
                    'Design phase',
                    'Development phase'
                ],
                'deadlines': [],
                'questions': [
                    'What is your budget range for this project?',
                    'When do you need the quotation by?',
                    'Are there any specific features or requirements that are critical?'
                ],
                'suggested_actions': [
                    'Prepare detailed quotation',
                    'Review requirements carefully',
                    'Check competitor pricing',
                    'Set realistic delivery timeline'
                ]
            },
            'reply_status': 'ready_to_send',
            'ai_reply_generated': True
        },
        {
            'id': 4,
            'subject': 'Having trouble with your AI system',
            'sender': 'Lisa Brown <lisa@startup.com>',
            'sender_email': 'lisa@startup.com',
            'body': 'Hi, I have been using your AI email system but I am experiencing some issues. The classification accuracy seems to be lower than expected. Could you help me troubleshoot this?',
            'timestamp': '2025-11-12T15:15:00Z',
            'classification': {
                'primary_classification': 'support',
                'confidence': 0.83,
                'is_processable': True,
                'all_classifications': {
                    'support': {'is_type': True, 'confidence': 0.83},
                    'enquiry': {'is_type': False, 'confidence': 0.55},
                    'complaint': {'is_type': False, 'confidence': 0.45},
                    'meeting': {'is_type': False, 'confidence': 0.20},
                    'quotation': {'is_type': False, 'confidence': 0.10}
                }
            },
            'summary': {
                'email_type': 'support',
                'urgency_level': 'medium',
                'processing_priority': 'high',
                'issue_description': 'Classification accuracy seems to be lower than expected',
                'category': 'technical',
                'questions': [
                    'What exactly are you experiencing?',
                    'When did this issue start?',
                    'Have you tried any troubleshooting steps already?'
                ],
                'suggested_actions': [
                    'Acknowledge issue promptly',
                    'Gather additional information',
                    'Provide temporary workaround if available',
                    'Escalate if needed'
                ]
            },
            'reply_status': 'ready_to_send',
            'ai_reply_generated': True
        },
        {
            'id': 5,
            'subject': 'Very disappointed with the service',
            'sender': 'Robert Davis <robert@company.com>',
            'sender_email': 'robert@company.com',
            'body': 'I am extremely disappointed with the service I received. The response time was much slower than promised and the quality of work did not meet my expectations.',
            'timestamp': '2025-11-12T15:10:00Z',
            'classification': {
                'primary_classification': 'complaint',
                'confidence': 0.88,
                'is_processable': True,
                'all_classifications': {
                    'complaint': {'is_type': True, 'confidence': 0.88},
                    'support': {'is_type': False, 'confidence': 0.35},
                    'enquiry': {'is_type': False, 'confidence': 0.15},
                    'meeting': {'is_type': False, 'confidence': 0.10},
                    'quotation': {'is_type': False, 'confidence': 0.05}
                }
            },
            'summary': {
                'email_type': 'complaint',
                'urgency_level': 'high',
                'processing_priority': 'high',
                'complaint_category': 'service',
                'severity': 'high',
                'questions': [
                    'Could you provide more details about your experience?',
                    'What would you like us to do to resolve this?',
                    'When did this issue occur?'
                ],
                'suggested_actions': [
                    'Acknowledge concern immediately',
                    'Investigate issue thoroughly',
                    'Provide detailed explanation',
                    'Offer appropriate resolution'
                ]
            },
            'reply_status': 'ready_to_send',
            'ai_reply_generated': True
        }
    ]
    
    return sample_emails

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })

@app.route('/api/emails', methods=['GET'])
def get_emails():
    """Get all processed emails with classifications"""
    # Generate sample data if no real data available
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    return jsonify({
        'emails': processed_emails_data,
        'total_count': len(processed_emails_data),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """Get dashboard statistics"""
    # Generate sample data if no real data available
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    # Calculate statistics
    total_emails = len(processed_emails_data)
    
    # Count by email type
    email_types = {}
    confidence_levels = {'high': 0, 'medium': 0, 'low': 0, 'very_low': 0}
    
    for email in processed_emails_data:
        classification = email.get('classification', {})
        email_type = classification.get('primary_classification', 'unknown')
        confidence = classification.get('confidence', 0)
        
        # Count email types
        if email_type not in email_types:
            email_types[email_type] = 0
        email_types[email_type] += 1
        
        # Categorize confidence levels
        if confidence >= 0.8:
            confidence_levels['high'] += 1
        elif confidence >= 0.6:
            confidence_levels['medium'] += 1
        elif confidence >= 0.4:
            confidence_levels['low'] += 1
        else:
            confidence_levels['very_low'] += 1
    
    # Get replies sent count
    replies_sent = sum(1 for email in processed_emails_data if email.get('ai_reply_generated', False))
    
    # Calculate success rate
    success_rate = (replies_sent / total_emails * 100) if total_emails > 0 else 0
    
    return jsonify({
        'total_emails': total_emails,
        'email_types': email_types,
        'confidence_levels': confidence_levels,
        'replies_sent': replies_sent,
        'success_rate': round(success_rate, 1),
        'last_updated': datetime.now().isoformat()
    })

@app.route('/api/emails/<int:email_id>', methods=['GET'])
def get_email_details(email_id):
    """Get detailed information for a specific email"""
    # Generate sample data if no real data available
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    # Find email by ID
    email = next((e for e in processed_emails_data if e['id'] == email_id), None)
    
    if not email:
        return jsonify({'error': 'Email not found'}), 404
    
    return jsonify(email)

@app.route('/api/emails/type/<email_type>', methods=['GET'])
def get_emails_by_type(email_type):
    """Get emails filtered by type"""
    # Generate sample data if no real data available
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    # Filter emails by type
    filtered_emails = [
        email for email in processed_emails_data 
        if email.get('classification', {}).get('primary_classification', '').lower() == email_type.lower()
    ]
    
    return jsonify({
        'emails': filtered_emails,
        'count': len(filtered_emails),
        'type': email_type,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/process-email', methods=['POST'])
def process_email():
    """Process a new email (for testing)"""
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No email data provided'}), 400
    
    try:
        # Classify the email
        classification = classifier.classify_email(data)
        
        # Extract details
        details = classifier.extract_email_details(data, classification)
        
        # Generate reply
        reply = reply_generator.generate_ai_reply(data, classification, details)
        
        # Create processed email object
        processed_email = {
            'id': len(processed_emails_data) + 1,
            'subject': data.get('subject', ''),
            'sender': data.get('sender', ''),
            'sender_email': data.get('sender_email', ''),
            'body': data.get('body', ''),
            'timestamp': datetime.now().isoformat(),
            'classification': classification,
            'summary': details,
            'reply_status': reply.get('status', 'ready_to_send'),
            'ai_reply_generated': True
        }
        
        # Add to processed emails
        processed_emails_data.append(processed_email)
        
        return jsonify({
            'processed_email': processed_email,
            'reply': reply,
            'message': 'Email processed successfully'
        })
        
    except Exception as e:
        return jsonify({'error': f'Failed to process email: {str(e)}'}), 500

# Additional API endpoints for better functionality

@app.route('/api/emails/filter', methods=['POST'])
def filter_emails():
    """Filter emails based on various criteria"""
    data = request.get_json()
    
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    filtered_emails = processed_emails_data.copy()
    
    # Filter by classification
    email_type = data.get('email_type', '').lower()
    if email_type and email_type != 'all':
        filtered_emails = [
            email for email in filtered_emails
            if email.get('classification', {}).get('primary_classification', '').lower() == email_type
        ]
    
    # Filter by confidence level
    min_confidence = data.get('min_confidence', 0.0)
    if min_confidence > 0:
        filtered_emails = [
            email for email in filtered_emails
            if email.get('classification', {}).get('confidence', 0) >= min_confidence
        ]
    
    # Filter by sender
    sender_filter = data.get('sender_filter', '').lower()
    if sender_filter:
        filtered_emails = [
            email for email in filtered_emails
            if sender_filter in email.get('sender', '').lower()
        ]
    
    return jsonify({
        'emails': filtered_emails,
        'total_count': len(filtered_emails),
        'filters_applied': {
            'email_type': email_type,
            'min_confidence': min_confidence,
            'sender_filter': sender_filter
        }
    })

@app.route('/api/emails/search', methods=['GET'])
def search_emails():
    """Search emails by subject, sender, or content"""
    query = request.args.get('q', '').lower()
    
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    if not query:
        return jsonify({
            'emails': processed_emails_data[:50],  # Return first 50 if no query
            'total_count': len(processed_emails_data),
            'query': query
        })
    
    matching_emails = []
    for email in processed_emails_data:
        subject = email.get('subject', '').lower()
        sender = email.get('sender', '').lower()
        body = email.get('body', '').lower()
        
        if (query in subject or query in sender or query in body):
            matching_emails.append(email)
    
    return jsonify({
        'emails': matching_emails,
        'total_count': len(matching_emails),
        'query': query
    })

@app.route('/api/emails/paginated', methods=['GET'])
def get_paginated_emails():
    """Get emails with pagination"""
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))
    
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    # Calculate pagination
    total_emails = len(processed_emails_data)
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    
    paginated_emails = processed_emails_data[start_idx:end_idx]
    
    return jsonify({
        'emails': paginated_emails,
        'pagination': {
            'current_page': page,
            'per_page': per_page,
            'total_emails': total_emails,
            'total_pages': (total_emails + per_page - 1) // per_page,
            'has_next': end_idx < total_emails,
            'has_prev': page > 1
        }
    })

@app.route('/api/emails/statistics', methods=['GET'])
def get_detailed_statistics():
    """Get detailed email statistics"""
    if not processed_emails_data:
        processed_emails_data.extend(generate_sample_emails())
    
    total_emails = len(processed_emails_data)
    
    # Classification statistics
    classification_stats = {}
    confidence_ranges = {'high': 0, 'medium': 0, 'low': 0, 'very_low': 0}
    urgency_stats = {'high': 0, 'medium': 0, 'low': 0}
    reply_stats = {'sent': 0, 'pending': 0, 'draft': 0}
    
    for email in processed_emails_data:
        # Classification stats
        classification = email.get('classification', {})
        primary_type = classification.get('primary_classification', 'unknown')
        classification_stats[primary_type] = classification_stats.get(primary_type, 0) + 1
        
        # Confidence stats
        confidence = classification.get('confidence', 0)
        if confidence >= 0.8:
            confidence_ranges['high'] += 1
        elif confidence >= 0.6:
            confidence_ranges['medium'] += 1
        elif confidence >= 0.4:
            confidence_ranges['low'] += 1
        else:
            confidence_ranges['very_low'] += 1
        
        # Urgency stats
        summary = email.get('summary', {})
        urgency = summary.get('urgency_level', 'medium')
        urgency_stats[urgency] = urgency_stats.get(urgency, 0) + 1
        
        # Reply stats
        reply_status = email.get('reply_status', 'pending')
        if 'sent' in reply_status:
            reply_stats['sent'] += 1
        elif 'draft' in reply_status:
            reply_stats['draft'] += 1
        else:
            reply_stats['pending'] += 1
    
    # Top senders
    sender_counts = {}
    for email in processed_emails_data:
        sender = email.get('sender_email', '')
        if sender:
            sender_counts[sender] = sender_counts.get(sender, 0) + 1
    
    top_senders = sorted(sender_counts.items(), key=lambda x: x[1], reverse=True)[:5]
    
    return jsonify({
        'overview': {
            'total_emails': total_emails,
            'unique_senders': len(sender_counts),
            'average_confidence': sum(email.get('classification', {}).get('confidence', 0)
                                    for email in processed_emails_data) / total_emails if total_emails > 0 else 0
        },
        'classifications': classification_stats,
        'confidence_distribution': confidence_ranges,
        'urgency_distribution': urgency_stats,
        'reply_status': reply_stats,
        'top_senders': top_senders,
        'generated_at': datetime.now().isoformat()
    })

if __name__ == '__main__':
    # Load existing data on startup
    load_recent_reports()
    
    # Start Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)