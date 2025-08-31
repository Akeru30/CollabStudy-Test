from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime
import uuid
import json
import random
import re

app = Flask(__name__)
app.config['SECRET_KEY'] = 'CollabStudy2024SecretKey123!@#'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///collabstudy.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# AI Configuration
app.config['OPENAI_API_KEY'] = os.environ.get('OPENAI_API_KEY', '')  # Set this environment variable for OpenAI
app.config['USE_OPENAI'] = bool(app.config['OPENAI_API_KEY'])

db = SQLAlchemy(app)

# Enhanced AI Study Assistant Class
class AIStudyAssistant:
    def __init__(self):
        self.knowledge_base = {
            'mathematics': {
                'algebra': {
                    'concepts': ['variables', 'equations', 'inequalities', 'functions', 'polynomials', 'factoring'],
                    'responses': [
                        "Algebra is about working with symbols and variables. The key is to understand that letters represent numbers we don't know yet.",
                        "When solving equations, remember: whatever you do to one side, you must do to the other side to keep it balanced.",
                        "Start with simple equations and gradually work your way up to more complex ones. Practice is key!"
                    ]
                },
                'calculus': {
                    'concepts': ['limits', 'derivatives', 'integrals', 'applications'],
                    'responses': [
                        "Calculus is the study of continuous change. It builds on algebra and trigonometry.",
                        "Start with understanding limits - they're the foundation of calculus.",
                        "Derivatives tell us about rates of change, while integrals help us find areas and accumulated quantities."
                    ]
                },
                'geometry': {
                    'concepts': ['shapes', 'angles', 'triangles', 'circles', 'area', 'perimeter'],
                    'responses': [
                        "Geometry is visual! Drawing diagrams is crucial for understanding geometric concepts.",
                        "Remember the basic formulas: area of rectangle = length × width, area of circle = πr².",
                        "Triangles are fundamental - the sum of angles in any triangle is always 180 degrees."
                    ]
                }
            },
            'science': {
                'physics': {
                    'concepts': ['force', 'motion', 'energy', 'waves', 'electricity', 'magnetism'],
                    'responses': [
                        "Physics explains how the universe works! Start with basic concepts like force and motion.",
                        "Energy is never created or destroyed, only transformed from one form to another.",
                        "Understanding units and measurements is crucial in physics."
                    ]
                },
                'chemistry': {
                    'concepts': ['atoms', 'molecules', 'reactions', 'bonding', 'acids', 'bases'],
                    'responses': [
                        "Chemistry is the study of matter and its changes. Everything is made of atoms!",
                        "Chemical reactions involve the rearrangement of atoms to form new substances.",
                        "Understanding the periodic table helps predict how elements will behave."
                    ]
                },
                'biology': {
                    'concepts': ['cells', 'genetics', 'evolution', 'ecosystems', 'anatomy'],
                    'responses': [
                        "Biology is the study of life! From tiny cells to complex ecosystems.",
                        "All living things are made of cells - they're the basic units of life.",
                        "DNA contains the instructions for building and maintaining living organisms."
                    ]
                }
            },
            'computer_science': {
                'programming': {
                    'concepts': ['variables', 'loops', 'functions', 'data structures', 'algorithms'],
                    'responses': [
                        "Programming is like learning a new language! Start with the basics and practice regularly.",
                        "Break down complex problems into smaller, manageable steps.",
                        "Don't worry about memorizing everything - focus on understanding concepts and knowing where to look things up."
                    ]
                },
                'algorithms': {
                    'concepts': ['sorting', 'searching', 'complexity', 'optimization'],
                    'responses': [
                        "Algorithms are step-by-step procedures for solving problems.",
                        "Understanding time and space complexity helps you choose the right algorithm.",
                        "Start with simple algorithms and gradually learn more complex ones."
                    ]
                }
            }
        }
        
        self.study_tips = {
            'elementary': [
                "Make learning fun with games and hands-on activities!",
                "Read together and ask lots of questions.",
                "Use visual aids like pictures and diagrams.",
                "Take short breaks between study sessions."
            ],
            'high_school': [
                "Develop good study habits now - they'll help you in college!",
                "Use planners and create study schedules.",
                "Find your optimal study environment.",
                "Join study groups and help each other learn."
            ],
            'college': [
                "Time management is crucial - use the Pomodoro technique.",
                "Don't hesitate to ask professors for help.",
                "Form study groups with classmates.",
                "Review material regularly, not just before exams."
            ]
        }
    
    def generate_response(self, user_message, user_grade_level=None):
        """Generate intelligent AI response based on user message and context"""
        message_lower = user_message.lower()
        
        # Extract key information from the message
        subject = self._identify_subject(message_lower)
        topic = self._identify_topic(message_lower, subject)
        question_type = self._identify_question_type(message_lower)
        
        # Generate contextual response
        if subject and topic:
            return self._generate_subject_specific_response(subject, topic, user_grade_level, message_lower)
        elif question_type == 'study_help':
            return self._generate_study_advice(user_grade_level, message_lower)
        elif question_type == 'general_help':
            return self._generate_general_help(message_lower)
        else:
            return self._generate_adaptive_response(message_lower, user_grade_level)
    
    def _identify_subject(self, message):
        """Identify the main subject from the message"""
        subjects = {
            'mathematics': ['math', 'mathematics', 'algebra', 'calculus', 'geometry', 'trigonometry', 'statistics'],
            'science': ['science', 'physics', 'chemistry', 'biology', 'experiment', 'scientific'],
            'computer_science': ['programming', 'code', 'computer', 'algorithm', 'software', 'coding']
        }
        
        for subject, keywords in subjects.items():
            if any(keyword in message for keyword in keywords):
                return subject
        return None
    
    def _identify_topic(self, message, subject):
        """Identify specific topic within a subject"""
        if not subject or subject not in self.knowledge_base:
            return None
        
        topics = self.knowledge_base[subject]
        for topic, data in topics.items():
            if topic in message or any(concept in message for concept in data['concepts']):
                return topic
        return None
    
    def _identify_question_type(self, message):
        """Identify the type of question being asked"""
        study_keywords = ['study', 'learn', 'understand', 'help', 'confused', 'difficult', 'hard']
        if any(keyword in message for keyword in study_keywords):
            return 'study_help'
        return 'general'
    
    def _generate_subject_specific_response(self, subject, topic, grade_level, original_message):
        """Generate a response specific to the subject and topic"""
        if subject not in self.knowledge_base or topic not in self.knowledge_base[subject]:
            return self._generate_adaptive_response(original_message, grade_level)
        
        topic_data = self.knowledge_base[subject][topic]
        base_response = random.choice(topic_data['responses'])
        
        # Add grade-specific advice
        grade_advice = self._get_grade_specific_advice(grade_level, subject)
        
        # Add follow-up question
        follow_up = self._generate_follow_up_question(subject, topic, original_message)
        
        return f"{base_response}\n\n{grade_advice}\n\n{follow_up}"
    
    def _generate_study_advice(self, grade_level, message):
        """Generate study advice based on grade level"""
        if grade_level:
            grade_category = self._categorize_grade_level(grade_level)
            if grade_category in self.study_tips:
                tips = self.study_tips[grade_category]
                selected_tips = random.sample(tips, min(2, len(tips)))
                tips_text = "\n• ".join(selected_tips)
                return f"Here are some study tips for your level:\n\n• {tips_text}\n\nWhat specific topic are you finding challenging?"
        
        general_tips = [
            "Break down complex topics into smaller parts.",
            "Use active learning techniques like explaining concepts to others.",
            "Practice regularly and review material periodically.",
            "Find a study method that works best for you."
        ]
        selected_tips = random.sample(general_tips, 2)
        tips_text = "\n• ".join(selected_tips)
        return f"Here are some general study strategies:\n\n• {tips_text}\n\nWhat subject are you working on?"
    
    def _generate_general_help(self, message):
        """Generate general help response"""
        responses = [
            "I'm here to help you with your studies! What subject or topic would you like to explore?",
            "Learning is a journey, and I'm here to guide you. What would you like to learn about today?",
            "Every question is a step toward understanding. What are you curious about?",
            "I can help with math, science, programming, study strategies, and more. What would you like to work on?"
        ]
        return random.choice(responses)
    
    def _generate_adaptive_response(self, message, grade_level):
        """Generate an adaptive response based on the message content"""
        # Look for specific keywords and provide targeted responses
        if any(word in message for word in ['problem', 'solve', 'solution']):
            return "I can help you solve problems! Let's break it down step by step. What specific problem are you working on?"
        
        if any(word in message for word in ['formula', 'equation', 'calculate']):
            return "Formulas and equations can be tricky! Let's work through this together. What are you trying to calculate?"
        
        if any(word in message for word in ['concept', 'theory', 'principle']):
            return "Understanding concepts is key to learning! Let me help explain this in a way that makes sense. What concept are you studying?"
        
        if any(word in message for word in ['practice', 'exercise', 'homework']):
            return "Practice makes perfect! Let's work through some exercises together. What type of practice problems are you doing?"
        
        # Default response
        return "I'd love to help you with your studies! Can you tell me more about what you're working on or what you'd like to learn?"
    
    def _get_grade_specific_advice(self, grade_level, subject):
        """Get grade-specific advice for a subject"""
        if not grade_level:
            return ""
        
        grade_category = self._categorize_grade_level(grade_level)
        
        advice = {
            'elementary': f"For elementary students studying {subject}: Take your time, ask questions, and don't be afraid to make mistakes - that's how we learn!",
            'high_school': f"For high school students studying {subject}: Build a strong foundation now - these concepts will be important for college and beyond.",
            'college': f"For college students studying {subject}: Connect concepts to real-world applications and don't hesitate to seek help from professors or tutors."
        }
        
        return advice.get(grade_category, "")
    
    def _categorize_grade_level(self, grade_level):
        """Categorize grade level into broad categories"""
        if not grade_level:
            return 'general'
        
        grade_lower = grade_level.lower()
        if 'elementary' in grade_lower:
            return 'elementary'
        elif 'high school' in grade_lower or 'senior high' in grade_lower:
            return 'high_school'
        elif 'college' in grade_lower or 'grad school' in grade_lower:
            return 'college'
        else:
            return 'general'
    
    def _generate_follow_up_question(self, subject, topic, original_message):
        """Generate a relevant follow-up question"""
        follow_ups = {
            'mathematics': {
                'algebra': "What specific algebra concept are you working on?",
                'calculus': "Are you studying limits, derivatives, or integrals?",
                'geometry': "Are you working with shapes, angles, or proofs?"
            },
            'science': {
                'physics': "What physics topic are you studying?",
                'chemistry': "What chemistry concept are you learning?",
                'biology': "What biological topic are you exploring?"
            },
            'computer_science': {
                'programming': "What programming language are you learning?",
                'algorithms': "What type of algorithm are you studying?"
            }
        }
        
        if subject in follow_ups and topic in follow_ups[subject]:
            return follow_ups[subject][topic]
        
        return "What specific aspect would you like to focus on?"

# Initialize AI Assistant
ai_assistant = AIStudyAssistant()

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    grade_level = db.Column(db.String(50))  # e.g., "9th Grade", "College Freshman"
    personality_type = db.Column(db.String(50))  # e.g., "Extrovert", "Introvert", "Analytical"
    learning_style = db.Column(db.String(50))  # e.g., "Visual", "Auditory", "Kinesthetic"
    preferred_subjects = db.Column(db.Text)  # JSON string of preferred subjects
    available_times = db.Column(db.Text)  # JSON string of available study times
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_online = db.Column(db.Boolean, default=False)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    study_groups = db.relationship('StudyGroupMember', back_populates='user')
    messages = db.relationship('Message', back_populates='user')
    ai_conversations = db.relationship('AIConversation', back_populates='user')

class StudyGroup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    subject = db.Column(db.String(100))
    is_private = db.Column(db.Boolean, default=False)
    max_members = db.Column(db.Integer, default=10)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    # Relationships
    members = db.relationship('StudyGroupMember', back_populates='group')
    messages = db.relationship('Message', back_populates='group')

class StudyGroupMember(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    group_id = db.Column(db.Integer, db.ForeignKey('study_group.id'), nullable=False)
    joined_at = db.Column(db.DateTime, default=datetime.utcnow)
    role = db.Column(db.String(20), default='member')  # member, moderator, admin
    
    # Relationships
    user = db.relationship('User', back_populates='study_groups')
    group = db.relationship('StudyGroup', back_populates='members')

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    group_id = db.Column(db.Integer, db.ForeignKey('study_group.id'), nullable=False)
    message_type = db.Column(db.String(20), default='text')  # text, file, image
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', back_populates='messages')
    group = db.relationship('StudyGroup', back_populates='messages')

class AIConversation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    subject = db.Column(db.String(100))  # e.g., "mathematics", "science", "programming"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', back_populates='ai_conversations')

class StudySession(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    group_id = db.Column(db.Integer, db.ForeignKey('study_group.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime)
    max_participants = db.Column(db.Integer, default=10)
    is_active = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('Test.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('index'))
    
    user = User.query.get(session['user_id'])
    if not user:
        return redirect(url_for('index'))
    
    return render_template('dashboard.html')



@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    
    # Check if user already exists
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already taken'}), 400
    
    # Create new user with onboarding data
    new_user = User(
        username=data['username'],
        email=data['email'],
        password_hash=generate_password_hash(data['password']),
        full_name=data['full_name'],
        grade_level=data.get('grade_level'),
        personality_type=data.get('personality_type'),
        learning_style=data.get('learning_style'),
        preferred_subjects=json.dumps(data.get('preferred_subjects', [])) if data.get('preferred_subjects') else None,
        available_times=json.dumps(data.get('available_times', [])) if data.get('available_times') else None
    )
    
    db.session.add(new_user)
    db.session.commit()
    
    # Log in the user immediately after registration
    session['user_id'] = new_user.id
    new_user.is_online = True
    new_user.last_seen = datetime.utcnow()
    db.session.commit()
    
    return jsonify({
        'message': 'User registered successfully', 
        'user_id': new_user.id,
        'user': {
            'id': new_user.id,
            'username': new_user.username,
            'email': new_user.email,
            'full_name': new_user.full_name
        }
    }), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    print(f"Login attempt for email: {data['email']}")
    user = User.query.filter_by(email=data['email']).first()
    
    if user and check_password_hash(user.password_hash, data['password']):
        print(f"Login successful for user: {user.username}")
        session['user_id'] = user.id
        print(f"Session after login: {session}")
        user.is_online = True
        user.last_seen = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Login successful',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'full_name': user.full_name
            }
        })
    
    print("Login failed - invalid credentials")
    return jsonify({'error': 'Invalid credentials'}), 401

@app.route('/api/logout')
def logout():
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
        if user:
            user.is_online = False
            user.last_seen = datetime.utcnow()
            db.session.commit()
        session.pop('user_id', None)
    
    return jsonify({'message': 'Logout successful'})

@app.route('/api/onboarding', methods=['POST'])
def save_onboarding():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        data = request.get_json()
        user = User.query.get(session['user_id'])
        
        if user:
            user.grade_level = data.get('grade_level')
            user.personality_type = data.get('personality_type')
            user.learning_style = data.get('learning_style')
            # Convert lists to JSON strings for storage
            if data.get('preferred_subjects'):
                import json
                user.preferred_subjects = json.dumps(data.get('preferred_subjects'))
            if data.get('available_times'):
                user.available_times = json.dumps(data.get('available_times'))
            
            db.session.commit()
            
            return jsonify({'message': 'Onboarding completed successfully'})
        
        return jsonify({'error': 'User not found'}), 404
    except Exception as e:
        print(f"Onboarding error: {e}")
        return jsonify({'error': 'Server error occurred'}), 500

@app.route('/api/groups', methods=['GET'])
def get_groups():
    groups = StudyGroup.query.filter_by(is_private=False).all()
    group_list = []
    
    for group in groups:
        member_count = len(group.members)
        group_list.append({
            'id': group.id,
            'name': group.name,
            'description': group.description,
            'subject': group.subject,
            'member_count': member_count,
            'max_members': group.max_members,
            'created_at': group.created_at.isoformat()
        })
    
    return jsonify(group_list)

@app.route('/api/groups', methods=['POST'])
def create_group():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    
    new_group = StudyGroup(
        name=data['name'],
        description=data['description'],
        subject=data['subject'],
        is_private=data.get('is_private', False),
        max_members=data.get('max_members', 10),
        created_by=session['user_id']
    )
    
    db.session.add(new_group)
    db.session.commit()
    
    # Add creator as admin member
    member = StudyGroupMember(
        user_id=session['user_id'],
        group_id=new_group.id,
        role='admin'
    )
    db.session.add(member)
    db.session.commit()
    
    return jsonify({'message': 'Group created successfully', 'group_id': new_group.id}), 201

@app.route('/api/groups/<int:group_id>/join', methods=['POST'])
def join_group(group_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    group = StudyGroup.query.get_or_404(group_id)
    
    # Check if already a member
    existing_member = StudyGroupMember.query.filter_by(
        user_id=session['user_id'],
        group_id=group_id
    ).first()
    
    if existing_member:
        return jsonify({'error': 'Already a member of this group'}), 400
    
    # Check if group is full
    if len(group.members) >= group.max_members:
        return jsonify({'error': 'Group is full'}), 400
    
    member = StudyGroupMember(
        user_id=session['user_id'],
        group_id=group_id
    )
    
    db.session.add(member)
    db.session.commit()
    
    return jsonify({'message': 'Joined group successfully'})

# AI Study Assistant Endpoint
@app.route('/api/ai/assistant', methods=['POST'])
def ai_study_assistant():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        data = request.get_json()
        user = User.query.get(session['user_id'])
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        user_message = data.get('message', '').strip()
        if not user_message:
            return jsonify({'error': 'Message is required'}), 400
        
        # Generate AI response
        ai_response = ai_assistant.generate_response(user_message, user.grade_level)
        
        # Save conversation to database
        conversation = AIConversation(
            user_id=user.id,
            message=user_message,
            response=ai_response,
            subject=data.get('subject', 'general')
        )
        db.session.add(conversation)
        db.session.commit()
        
        return jsonify({
            'response': ai_response,
            'conversation_id': conversation.id,
            'timestamp': conversation.created_at.isoformat()
        })
        
    except Exception as e:
        print(f"AI Assistant error: {e}")
        return jsonify({'error': 'Server error occurred'}), 500

# AI Conversation History
@app.route('/api/ai/conversations', methods=['GET'])
def get_ai_conversations():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user = User.query.get(session['user_id'])
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Get recent conversations (last 20)
        conversations = AIConversation.query.filter_by(user_id=user.id)\
            .order_by(AIConversation.created_at.desc())\
            .limit(20)\
            .all()
        
        conversation_list = []
        for conv in conversations:
            conversation_list.append({
                'id': conv.id,
                'message': conv.message,
                'response': conv.response,
                'subject': conv.subject,
                'timestamp': conv.created_at.isoformat()
            })
        
        return jsonify(conversation_list)
        
    except Exception as e:
        print(f"Error fetching conversations: {e}")
        return jsonify({'error': 'Server error occurred'}), 500

@app.route('/api/ai/match', methods=['GET'])
def ai_match_users():
    """AI endpoint to match users based on their onboarding preferences"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    current_user = User.query.get(session['user_id'])
    if not current_user:
        return jsonify({'error': 'User not found'}), 404
    
    # Get all users with completed onboarding
    users_with_preferences = User.query.filter(
        User.grade_level.isnot(None),
        User.personality_type.isnot(None),
        User.learning_style.isnot(None),
        User.preferred_subjects.isnot(None)
    ).all()
    
    matches = []
    
    for user in users_with_preferences:
        if user.id == current_user.id:
            continue  # Skip current user
            
        # Calculate compatibility score based on preferences
        compatibility_score = 0
        matching_criteria = []
        
        # Grade level compatibility (same grade = higher score)
        if user.grade_level == current_user.grade_level:
            compatibility_score += 30
            matching_criteria.append(f"Same grade level: {user.grade_level}")
        
        # Personality compatibility
        if user.personality_type == current_user.personality_type:
            compatibility_score += 25
            matching_criteria.append(f"Same personality type: {user.personality_type}")
        
        # Learning style compatibility
        if user.learning_style == current_user.learning_style:
            compatibility_score += 25
            matching_criteria.append(f"Same learning style: {user.learning_style}")
        
        # Subject preferences overlap
        try:
            current_subjects = json.loads(current_user.preferred_subjects) if current_user.preferred_subjects else []
            user_subjects = json.loads(user.preferred_subjects) if user.preferred_subjects else []
            
            if current_subjects and user_subjects:
                common_subjects = set(current_subjects) & set(user_subjects)
                if common_subjects:
                    subject_score = len(common_subjects) * 5  # 5 points per common subject
                    compatibility_score += min(subject_score, 20)  # Cap at 20 points
                    matching_criteria.append(f"Common subjects: {', '.join(common_subjects)}")
        except:
            pass
        
        # Available times overlap
        try:
            current_times = json.loads(current_user.available_times) if current_user.available_times else []
            user_times = json.loads(user.available_times) if user.available_times else []
            
            if current_times and user_times:
                common_times = set(current_times) & set(user_times)
                if common_times:
                    time_score = len(common_times) * 3  # 3 points per common time slot
                    compatibility_score += min(time_score, 15)  # Cap at 15 points
                    matching_criteria.append(f"Common study times: {', '.join(common_times)}")
        except:
            pass
        
        # Only include users with meaningful compatibility
        if compatibility_score >= 20:
            matches.append({
                'user_id': user.id,
                'username': user.username,
                'full_name': user.full_name,
                'grade_level': user.grade_level,
                'personality_type': user.personality_type,
                'learning_style': user.learning_style,
                'compatibility_score': compatibility_score,
                'matching_criteria': matching_criteria
            })
    
    # Sort by compatibility score (highest first)
    matches.sort(key=lambda x: x['compatibility_score'], reverse=True)
    
    return jsonify({
        'current_user': {
            'id': current_user.id,
            'username': current_user.username,
            'grade_level': current_user.grade_level,
            'personality_type': current_user.personality_type,
            'learning_style': current_user.learning_style,
            'preferred_subjects': current_user.preferred_subjects
        },
        'matches': matches[:10]  # Return top 10 matches
    })

@app.route('/api/groups/<int:group_id>/messages', methods=['GET'])
def get_messages(group_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    # Check if user is member of the group
    member = StudyGroupMember.query.filter_by(
        user_id=session['user_id'],
        group_id=group_id
    ).first()
    
    if not member:
        return jsonify({'error': 'Not a member of this group'}), 403
    
    messages = Message.query.filter_by(group_id=group_id).order_by(Message.created_at.desc()).limit(50).all()
    
    message_list = []
    for msg in reversed(messages):  # Reverse to get chronological order
        message_list.append({
            'id': msg.id,
            'content': msg.content,
            'user_id': msg.user_id,
            'username': msg.user.username,
            'message_type': msg.message_type,
            'created_at': msg.created_at.isoformat()
        })
    
    return jsonify(message_list)

@app.route('/api/groups/<int:group_id>/messages', methods=['POST'])
def send_message(group_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    # Check if user is member of the group
    member = StudyGroupMember.query.filter_by(
        user_id=session['user_id'],
        group_id=group_id
    ).first()
    
    if not member:
        return jsonify({'error': 'Not a member of this group'}), 403
    
    data = request.get_json()
    
    new_message = Message(
        content=data['content'],
        user_id=session['user_id'],
        group_id=group_id,
        message_type=data.get('message_type', 'text')
    )
    
    db.session.add(new_message)
    db.session.commit()
    
    return jsonify({
        'message': 'Message sent successfully',
        'message_id': new_message.id
    }), 201

@app.route('/api/users/online')
def get_online_users():
    online_users = User.query.filter_by(is_online=True).all()
    user_list = []
    
    for user in online_users:
        user_list.append({
            'id': user.id,
            'username': user.username,
            'full_name': user.full_name,
            'last_seen': user.last_seen.isoformat()
        })
    
    return jsonify(user_list)

@app.route('/api/users/<int:user_id>/profile')
def get_user_profile(user_id):
    user = User.query.get_or_404(user_id)
    
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'full_name': user.full_name,
        'created_at': user.created_at.isoformat(),
        'is_online': user.is_online,
        'last_seen': user.last_seen.isoformat()
    })

@app.route('/api/user/current')
def get_current_user():
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    user = User.query.get(session['user_id'])
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'full_name': user.full_name,
        'grade_level': user.grade_level,
        'personality_type': user.personality_type,
        'learning_style': user.learning_style,
        'preferred_subjects': user.preferred_subjects,
        'available_times': user.available_times,
        'created_at': user.created_at.isoformat(),
        'is_online': user.is_online,
        'last_seen': user.last_seen.isoformat()
    })

# Enhanced AI Study Assistant Class
class AIStudyAssistant:
    def __init__(self):
        self.knowledge_base = {
            'mathematics': {
                'algebra': {
                    'concepts': ['variables', 'equations', 'inequalities', 'functions', 'polynomials', 'factoring'],
                    'responses': [
                        "Algebra is about working with symbols and variables. The key is to understand that letters represent numbers we don't know yet.",
                        "When solving equations, remember: whatever you do to one side, you must do to the other side to keep it balanced.",
                        "Start with simple equations and gradually work your way up to more complex ones. Practice is key!"
                    ]
                },
                'calculus': {
                    'concepts': ['limits', 'derivatives', 'integrals', 'applications'],
                    'responses': [
                        "Calculus is the study of continuous change. It builds on algebra and trigonometry.",
                        "Start with understanding limits - they're the foundation of calculus.",
                        "Derivatives tell us about rates of change, while integrals help us find areas and accumulated quantities."
                    ]
                },
                'geometry': {
                    'concepts': ['shapes', 'angles', 'triangles', 'circles', 'area', 'perimeter'],
                    'responses': [
                        "Geometry is visual! Drawing diagrams is crucial for understanding geometric concepts.",
                        "Remember the basic formulas: area of rectangle = length × width, area of circle = πr².",
                        "Triangles are fundamental - the sum of angles in any triangle is always 180 degrees."
                    ]
                }
            },
            'science': {
                'physics': {
                    'concepts': ['force', 'motion', 'energy', 'waves', 'electricity', 'magnetism'],
                    'responses': [
                        "Physics explains how the universe works! Start with basic concepts like force and motion.",
                        "Energy is never created or destroyed, only transformed from one form to another.",
                        "Understanding units and measurements is crucial in physics."
                    ]
                },
                'chemistry': {
                    'concepts': ['atoms', 'molecules', 'reactions', 'bonding', 'acids', 'bases'],
                    'responses': [
                        "Chemistry is the study of matter and its changes. Everything is made of atoms!",
                        "Chemical reactions involve the rearrangement of atoms to form new substances.",
                        "Understanding the periodic table helps predict how elements will behave."
                    ]
                },
                'biology': {
                    'concepts': ['cells', 'genetics', 'evolution', 'ecosystems', 'anatomy'],
                    'responses': [
                        "Biology is the study of life! From tiny cells to complex ecosystems.",
                        "All living things are made of cells - they're the basic units of life.",
                        "DNA contains the instructions for building and maintaining living organisms."
                    ]
                }
            },
            'computer_science': {
                'programming': {
                    'concepts': ['variables', 'loops', 'functions', 'data structures', 'algorithms'],
                    'responses': [
                        "Programming is like learning a new language! Start with the basics and practice regularly.",
                        "Break down complex problems into smaller, manageable steps.",
                        "Don't worry about memorizing everything - focus on understanding concepts and knowing where to look things up."
                    ]
                },
                'algorithms': {
                    'concepts': ['sorting', 'searching', 'complexity', 'optimization'],
                    'responses': [
                        "Algorithms are step-by-step procedures for solving problems.",
                        "Understanding time and space complexity helps you choose the right algorithm.",
                        "Start with simple algorithms and gradually learn more complex ones."
                    ]
                }
            }
        }
        
        self.study_tips = {
            'elementary': [
                "Make learning fun with games and hands-on activities!",
                "Read together and ask lots of questions.",
                "Use visual aids like pictures and diagrams.",
                "Take short breaks between study sessions."
            ],
            'high_school': [
                "Develop good study habits now - they'll help you in college!",
                "Use planners and create study schedules.",
                "Find your optimal study environment.",
                "Join study groups and help each other learn."
            ],
            'college': [
                "Time management is crucial - use the Pomodoro technique.",
                "Don't hesitate to ask professors for help.",
                "Form study groups with classmates.",
                "Review material regularly, not just before exams."
            ]
        }
    
    def generate_response(self, user_message, user_grade_level=None):
        """Generate intelligent AI response based on user message and context"""
        message_lower = user_message.lower()
        
        # Extract key information from the message
        subject = self._identify_subject(message_lower)
        topic = self._identify_topic(message_lower, subject)
        question_type = self._identify_question_type(message_lower)
        
        # Generate contextual response
        if subject and topic:
            return self._generate_subject_specific_response(subject, topic, user_grade_level, message_lower)
        elif question_type == 'study_help':
            return self._generate_study_advice(user_grade_level, message_lower)
        elif question_type == 'general_help':
            return self._generate_general_help(message_lower)
        else:
            return self._generate_adaptive_response(message_lower, user_grade_level)
    
    def _identify_subject(self, message):
        """Identify the main subject from the message"""
        subjects = {
            'mathematics': ['math', 'mathematics', 'algebra', 'calculus', 'geometry', 'trigonometry', 'statistics'],
            'science': ['science', 'physics', 'chemistry', 'biology', 'experiment', 'scientific'],
            'computer_science': ['programming', 'code', 'computer', 'algorithm', 'software', 'coding']
        }
        
        for subject, keywords in subjects.items():
            if any(keyword in message for keyword in keywords):
                return subject
        return None
    
    def _identify_topic(self, message, subject):
        """Identify specific topic within a subject"""
        if not subject or subject not in self.knowledge_base:
            return None
        
        topics = self.knowledge_base[subject]
        for topic, data in topics.items():
            if topic in message or any(concept in message for concept in data['concepts']):
                return topic
        return None
    
    def _identify_question_type(self, message):
        """Identify the type of question being asked"""
        study_keywords = ['study', 'learn', 'understand', 'help', 'confused', 'difficult', 'hard']
        if any(keyword in message for keyword in study_keywords):
            return 'study_help'
        return 'general'
    
    def _generate_subject_specific_response(self, subject, topic, grade_level, original_message):
        """Generate a response specific to the subject and topic"""
        if subject not in self.knowledge_base or topic not in self.knowledge_base[subject]:
            return self._generate_adaptive_response(original_message, grade_level)
        
        topic_data = self.knowledge_base[subject][topic]
        base_response = random.choice(topic_data['responses'])
        
        # Add grade-specific advice
        grade_advice = self._get_grade_specific_advice(grade_level, subject)
        
        # Add follow-up question
        follow_up = self._generate_follow_up_question(subject, topic, original_message)
        
        return f"{base_response}\n\n{grade_advice}\n\n{follow_up}"
    
    def _generate_study_advice(self, grade_level, message):
        """Generate study advice based on grade level"""
        if grade_level:
            grade_category = self._categorize_grade_level(grade_level)
            if grade_category in self.study_tips:
                tips = self.study_tips[grade_category]
                selected_tips = random.sample(tips, min(2, len(tips)))
                tips_text = "\n• ".join(selected_tips)
                return f"Here are some study tips for your level:\n\n• {tips_text}\n\nWhat specific topic are you finding challenging?"
        
        general_tips = [
            "Break down complex topics into smaller parts.",
            "Use active learning techniques like explaining concepts to others.",
            "Practice regularly and review material periodically.",
            "Find a study method that works best for you."
        ]
        selected_tips = random.sample(general_tips, 2)
        tips_text = "\n• ".join(selected_tips)
        return f"Here are some general study strategies:\n\n• {tips_text}\n\nWhat subject are you working on?"
    
    def _generate_general_help(self, message):
        """Generate general help response"""
        responses = [
            "I'm here to help you with your studies! What subject or topic would you like to explore?",
            "Learning is a journey, and I'm here to guide you. What would you like to learn about today?",
            "Every question is a step toward understanding. What are you curious about?",
            "I can help with math, science, programming, study strategies, and more. What would you like to work on?"
        ]
        return random.choice(responses)
    
    def _generate_adaptive_response(self, message, grade_level):
        """Generate an adaptive response based on the message content"""
        # Look for specific keywords and provide targeted responses
        if any(word in message for word in ['problem', 'solve', 'solution']):
            return "I can help you solve problems! Let's break it down step by step. What specific problem are you working on?"
        
        if any(word in message for word in ['formula', 'equation', 'calculate']):
            return "Formulas and equations can be tricky! Let's work through this together. What are you trying to calculate?"
        
        if any(word in message for word in ['concept', 'theory', 'principle']):
            return "Understanding concepts is key to learning! Let me help explain this in a way that makes sense. What concept are you studying?"
        
        if any(word in message for word in ['practice', 'exercise', 'homework']):
            return "Practice makes perfect! Let's work through some exercises together. What type of practice problems are you doing?"
        
        # Default response
        return "I'd love to help you with your studies! Can you tell me more about what you're working on or what you'd like to learn?"
    
    def _get_grade_specific_advice(self, grade_level, subject):
        """Get grade-specific advice for a subject"""
        if not grade_level:
            return ""
        
        grade_category = self._categorize_grade_level(grade_level)
        
        advice = {
            'elementary': f"For elementary students studying {subject}: Take your time, ask questions, and don't be afraid to make mistakes - that's how we learn!",
            'high_school': f"For high school students studying {subject}: Build a strong foundation now - these concepts will be important for college and beyond.",
            'college': f"For college students studying {subject}: Connect concepts to real-world applications and don't hesitate to seek help from professors or tutors."
        }
        
        return advice.get(grade_category, "")
    
    def _categorize_grade_level(self, grade_level):
        """Categorize grade level into broad categories"""
        if not grade_level:
            return 'general'
        
        grade_lower = grade_level.lower()
        if 'elementary' in grade_lower:
            return 'elementary'
        elif 'high school' in grade_lower or 'senior high' in grade_lower:
            return 'high_school'
        elif 'college' in grade_lower or 'grad school' in grade_lower:
            return 'college'
        else:
            return 'general'
    
    def _generate_follow_up_question(self, subject, topic, original_message):
        """Generate a relevant follow-up question"""
        follow_ups = {
            'mathematics': {
                'algebra': "What specific algebra concept are you working on?",
                'calculus': "Are you studying limits, derivatives, or integrals?",
                'geometry': "Are you working with shapes, angles, or proofs?"
            },
            'science': {
                'physics': "What physics topic are you studying?",
                'chemistry': "What chemistry concept are you learning?",
                'biology': "What biological topic are you exploring?"
            },
            'computer_science': {
                'programming': "What programming language are you learning?",
                'algorithms': "What type of algorithm are you studying?"
            }
        }
        
        if subject in follow_ups and topic in follow_ups[subject]:
            return follow_ups[subject][topic]
        
        return "What specific aspect would you like to focus on?"

# Initialize AI Assistant
ai_assistant = AIStudyAssistant()

# Initialize database
def init_db():
    with app.app_context():
        # Create tables if they don't exist (don't drop existing data)
        db.create_all()
        
        # Create sample data if database is empty
        if not User.query.first():
            # Create admin user
            admin = User(
                username='admin',
                email='admin@collabstudy.edu',
                password_hash=generate_password_hash('CollabStudy2024!'),
                full_name='Administrator',
                grade_level='College 4th Year',
                personality_type='Analytical',
                learning_style='Visual',
                preferred_subjects=json.dumps(['Computer Science', 'Mathematics']),
                available_times=json.dumps(['Weekday Evening', 'Weekend Afternoon'])
            )
            db.session.add(admin)
            
            # Create sample study group
            sample_group = StudyGroup(
                name='Computer Science Study Group',
                description='A group for CS students to collaborate and learn together',
                subject='Computer Science',
                is_private=False,
                max_members=20,
                created_by=1
            )
            db.session.add(sample_group)
            db.session.commit()
            
            # Add admin to sample group
            member = StudyGroupMember(
                user_id=1,
                group_id=1,
                role='admin'
            )
            db.session.add(member)
            
            # Add sample messages
            sample_messages = [
                Message(content='Welcome to the CS Study Group!', user_id=1, group_id=1),
                Message(content='Feel free to ask questions and share resources.', user_id=1, group_id=1),
                Message(content='What topics would you like to study today?', user_id=1, group_id=1)
            ]
            
            for msg in sample_messages:
                db.session.add(msg)
            
            db.session.commit()
            print("Sample data created successfully!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
