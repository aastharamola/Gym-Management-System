from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from supabase import create_client, Client
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)  # Enable CORS for frontend communication

# Supabase configuration
SUPABASE_URL = os.getenv('SUPABASE_URL')
SUPABASE_KEY = os.getenv('SUPABASE_KEY')

# Check if Supabase credentials are configured
if not SUPABASE_URL or SUPABASE_URL == 'your_supabase_project_url':
    print("\n" + "="*70)
    print("⚠️  WARNING: Supabase credentials not configured!")
    print("="*70)
    print("The app is running in DEMO MODE with limited functionality.")
    print("\nTo enable full database features:")
    print("1. Create a free Supabase account at https://supabase.com")
    print("2. Create a new project")
    print("3. Go to Settings → API and copy your credentials")
    print("4. Edit the .env file with your SUPABASE_URL and SUPABASE_KEY")
    print("5. Run the schema.sql in Supabase SQL Editor")
    print("6. Restart this server")
    print("="*70 + "\n")
    supabase = None
else:
    try:
        supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
        print("\n✅ Successfully connected to Supabase!")
    except Exception as e:
        print(f"\n❌ Error connecting to Supabase: {e}")
        print("Running in DEMO MODE\n")
        supabase = None

# Secret key for session management
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# ============================================
# SERVE FRONTEND FILES
# ============================================

@app.route('/')
def index():
    """Serve the main index page"""
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    try:
        return send_from_directory('static', path)
    except:
        return send_from_directory('static', 'index.html')

# ============================================
# AUTHENTICATION ENDPOINTS
# ============================================

@app.route('/api/auth/signup', methods=['POST'])
def signup():
    """Register a new user"""
    if not supabase:
        return jsonify({'error': 'Database not configured. Please set up Supabase credentials in .env file'}), 503
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')
        role = data.get('role', 'member')
        first_name = data.get('first_name')
        last_name = data.get('last_name')
        
        if not email or not password:
            return jsonify({'error': 'Email and password required'}), 400
        
        # Create user in users table
        user_data = {
            'email': email,
            'password_hash': generate_password_hash(password),
            'role': role
        }
        
        user_response = supabase.table('users').insert(user_data).execute()
        user_id = user_response.data[0]['user_id']
        
        # Create corresponding member or trainer profile
        if role == 'member':
            member_data = {
                'user_id': user_id,
                'first_name': first_name,
                'last_name': last_name,
                'phone': data.get('phone', ''),
                'membership_status': 'active'
            }
            supabase.table('members').insert(member_data).execute()
        elif role == 'trainer':
            trainer_data = {
                'user_id': user_id,
                'first_name': first_name,
                'last_name': last_name,
                'phone': data.get('phone', ''),
                'specialization': data.get('specialization', '')
            }
            supabase.table('trainers').insert(trainer_data).execute()
        
        return jsonify({'message': 'User registered successfully', 'user_id': user_id}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')
        
        # Get user from database
        user_response = supabase.table('users').select('*').eq('email', email).execute()
        
        if not user_response.data:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        user = user_response.data[0]
        
        # Verify password
        if not check_password_hash(user['password_hash'], password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Get additional profile info
        profile = None
        if user['role'] == 'member':
            profile_response = supabase.table('members').select('*').eq('user_id', user['user_id']).execute()
            profile = profile_response.data[0] if profile_response.data else None
        elif user['role'] == 'trainer':
            profile_response = supabase.table('trainers').select('*').eq('user_id', user['user_id']).execute()
            profile = profile_response.data[0] if profile_response.data else None
        
        return jsonify({
            'message': 'Login successful',
            'user': {
                'user_id': user['user_id'],
                'email': user['email'],
                'role': user['role'],
                'profile': profile
            }
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# MEMBERS ENDPOINTS
# ============================================

@app.route('/api/members', methods=['GET'])
def get_members():
    """Get all members"""
    try:
        response = supabase.table('members').select('*').execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/members/<int:member_id>', methods=['GET'])
def get_member(member_id):
    """Get a specific member"""
    try:
        response = supabase.table('members').select('*').eq('member_id', member_id).execute()
        if response.data:
            return jsonify(response.data[0]), 200
        return jsonify({'error': 'Member not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/members/<int:member_id>', methods=['PUT'])
def update_member(member_id):
    """Update member information"""
    try:
        data = request.json
        response = supabase.table('members').update(data).eq('member_id', member_id).execute()
        return jsonify({'message': 'Member updated successfully', 'data': response.data}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/members/<int:member_id>', methods=['DELETE'])
def delete_member(member_id):
    """Delete a member"""
    try:
        supabase.table('members').delete().eq('member_id', member_id).execute()
        return jsonify({'message': 'Member deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# TRAINERS ENDPOINTS
# ============================================

@app.route('/api/trainers', methods=['GET'])
def get_trainers():
    """Get all trainers"""
    try:
        response = supabase.table('trainers').select('*').execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/trainers/<int:trainer_id>', methods=['GET'])
def get_trainer(trainer_id):
    """Get a specific trainer"""
    try:
        response = supabase.table('trainers').select('*').eq('trainer_id', trainer_id).execute()
        if response.data:
            return jsonify(response.data[0]), 200
        return jsonify({'error': 'Trainer not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/trainers', methods=['POST'])
def create_trainer():
    """Create a new trainer"""
    try:
        data = request.json
        response = supabase.table('trainers').insert(data).execute()
        return jsonify({'message': 'Trainer created successfully', 'data': response.data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# CLASSES ENDPOINTS
# ============================================

@app.route('/api/classes', methods=['GET'])
def get_classes():
    """Get all classes"""
    try:
        response = supabase.table('classes').select('*, trainers(first_name, last_name)').execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/classes/<int:class_id>', methods=['GET'])
def get_class(class_id):
    """Get a specific class"""
    try:
        response = supabase.table('classes').select('*, trainers(first_name, last_name)').eq('class_id', class_id).execute()
        if response.data:
            return jsonify(response.data[0]), 200
        return jsonify({'error': 'Class not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/classes', methods=['POST'])
def create_class():
    """Create a new class"""
    try:
        data = request.json
        response = supabase.table('classes').insert(data).execute()
        return jsonify({'message': 'Class created successfully', 'data': response.data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/classes/<int:class_id>', methods=['PUT'])
def update_class(class_id):
    """Update class information"""
    try:
        data = request.json
        response = supabase.table('classes').update(data).eq('class_id', class_id).execute()
        return jsonify({'message': 'Class updated successfully', 'data': response.data}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# CLASS BOOKINGS ENDPOINTS
# ============================================

@app.route('/api/bookings', methods=['POST'])
def create_booking():
    """Book a class for a member"""
    try:
        data = request.json
        member_id = data.get('member_id')
        class_id = data.get('class_id')
        
        # Check if class has capacity
        class_response = supabase.table('classes').select('capacity, current_bookings').eq('class_id', class_id).execute()
        if not class_response.data:
            return jsonify({'error': 'Class not found'}), 404
        
        class_info = class_response.data[0]
        if class_info['current_bookings'] >= class_info['capacity']:
            return jsonify({'error': 'Class is full'}), 400
        
        # Create booking
        booking_data = {
            'member_id': member_id,
            'class_id': class_id,
            'status': 'confirmed'
        }
        response = supabase.table('class_bookings').insert(booking_data).execute()
        return jsonify({'message': 'Booking created successfully', 'data': response.data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bookings/member/<int:member_id>', methods=['GET'])
def get_member_bookings(member_id):
    """Get all bookings for a member"""
    try:
        response = supabase.table('class_bookings').select('*, classes(class_name, schedule_day, start_time)').eq('member_id', member_id).execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bookings/<int:booking_id>', methods=['DELETE'])
def cancel_booking(booking_id):
    """Cancel a booking"""
    try:
        # Update status to cancelled instead of deleting
        response = supabase.table('class_bookings').update({'status': 'cancelled'}).eq('booking_id', booking_id).execute()
        return jsonify({'message': 'Booking cancelled successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# SUBSCRIPTIONS ENDPOINTS
# ============================================

@app.route('/api/subscriptions', methods=['GET'])
def get_subscriptions():
    """Get all subscriptions"""
    try:
        response = supabase.table('subscriptions').select('*, members(first_name, last_name)').execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/subscriptions/member/<int:member_id>', methods=['GET'])
def get_member_subscriptions(member_id):
    """Get subscriptions for a specific member"""
    try:
        response = supabase.table('subscriptions').select('*').eq('member_id', member_id).execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/subscriptions', methods=['POST'])
def create_subscription():
    """Create a new subscription"""
    try:
        data = request.json
        member_id = data.get('member_id')
        plan_type = data.get('plan_type')
        amount = data.get('amount')
        
        # Calculate end date based on plan type
        start_date = datetime.now()
        if plan_type == 'monthly':
            end_date = start_date + timedelta(days=30)
        elif plan_type == 'quarterly':
            end_date = start_date + timedelta(days=90)
        elif plan_type == 'half-yearly':
            end_date = start_date + timedelta(days=180)
        elif plan_type == 'yearly':
            end_date = start_date + timedelta(days=365)
        
        subscription_data = {
            'member_id': member_id,
            'plan_type': plan_type,
            'start_date': start_date.strftime('%Y-%m-%d'),
            'end_date': end_date.strftime('%Y-%m-%d'),
            'amount': amount,
            'status': 'active'
        }
        
        response = supabase.table('subscriptions').insert(subscription_data).execute()
        return jsonify({'message': 'Subscription created successfully', 'data': response.data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# PAYMENTS ENDPOINTS
# ============================================

@app.route('/api/payments', methods=['GET'])
def get_payments():
    """Get all payments"""
    try:
        response = supabase.table('payments').select('*, members(first_name, last_name)').execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/payments', methods=['POST'])
def create_payment():
    """Create a new payment"""
    try:
        data = request.json
        response = supabase.table('payments').insert(data).execute()
        return jsonify({'message': 'Payment recorded successfully', 'data': response.data}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/payments/member/<int:member_id>', methods=['GET'])
def get_member_payments(member_id):
    """Get payments for a specific member"""
    try:
        response = supabase.table('payments').select('*').eq('member_id', member_id).execute()
        return jsonify(response.data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# DASHBOARD STATISTICS
# ============================================

@app.route('/api/stats/dashboard', methods=['GET'])
def get_dashboard_stats():
    """Get dashboard statistics"""
    try:
        # Get counts
        members_count = supabase.table('members').select('member_id', count='exact').execute()
        trainers_count = supabase.table('trainers').select('trainer_id', count='exact').execute()
        classes_count = supabase.table('classes').select('class_id', count='exact').execute()
        
        # Get active subscriptions
        active_subs = supabase.table('subscriptions').select('subscription_id', count='exact').eq('status', 'active').execute()
        
        # Get recent payments (last 30 days)
        thirty_days_ago = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
        recent_payments = supabase.table('payments').select('amount').gte('payment_date', thirty_days_ago).execute()
        total_revenue = sum([p['amount'] for p in recent_payments.data]) if recent_payments.data else 0
        
        stats = {
            'total_members': members_count.count if hasattr(members_count, 'count') else len(members_count.data),
            'total_trainers': trainers_count.count if hasattr(trainers_count, 'count') else len(trainers_count.data),
            'total_classes': classes_count.count if hasattr(classes_count, 'count') else len(classes_count.data),
            'active_subscriptions': active_subs.count if hasattr(active_subs, 'count') else len(active_subs.data),
            'monthly_revenue': float(total_revenue)
        }
        
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# HEALTH CHECK
# ============================================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    status = {
        'status': 'running',
        'message': 'Gym Management API is running',
        'database': 'connected' if supabase else 'not configured',
        'version': '1.0.0'
    }
    
    if not supabase:
        status['setup_required'] = {
            'step_1': 'Create free account at https://supabase.com',
            'step_2': 'Create new project and wait for initialization',
            'step_3': 'Go to Settings → API and copy credentials',
            'step_4': 'Update .env file with SUPABASE_URL and SUPABASE_KEY',
            'step_5': 'Run database/schema.sql in Supabase SQL Editor',
            'step_6': 'Restart this server'
        }
    
    return jsonify(status), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
