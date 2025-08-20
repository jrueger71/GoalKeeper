from datetime import datetime
from app import db
from flask_dance.consumer.storage.sqla import OAuthConsumerMixin
from flask_login import UserMixin
from sqlalchemy import UniqueConstraint

# (IMPORTANT) This table is mandatory for Replit Auth, don't drop it.
class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.String, primary_key=True)
    email = db.Column(db.String, unique=True, nullable=True)
    first_name = db.Column(db.String, nullable=True)
    last_name = db.Column(db.String, nullable=True)
    profile_image_url = db.Column(db.String, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime,
                           default=datetime.now,
                           onupdate=datetime.now)

# (IMPORTANT) This table is mandatory for Replit Auth, don't drop it.
class OAuth(OAuthConsumerMixin, db.Model):
    user_id = db.Column(db.String, db.ForeignKey(User.id))
    browser_session_key = db.Column(db.String, nullable=False)
    user = db.relationship(User)

    __table_args__ = (UniqueConstraint(
        'user_id',
        'browser_session_key',
        'provider',
        name='uq_user_browser_session_key_provider',
    ),)

class Player(db.Model):
    __tablename__ = 'players'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    position = db.Column(db.String(50), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    nationality = db.Column(db.String(50), nullable=False)
    height = db.Column(db.Float, nullable=True)  # in cm
    weight = db.Column(db.Float, nullable=True)  # in kg
    bio = db.Column(db.Text, nullable=True)
    profile_image_url = db.Column(db.String(255), nullable=True)
    
    # Contact information
    phone = db.Column(db.String(20), nullable=True)
    email = db.Column(db.String(100), nullable=True)
    
    # Current club information
    current_club = db.Column(db.String(100), nullable=True)
    contract_start = db.Column(db.Date, nullable=True)
    contract_end = db.Column(db.Date, nullable=True)
    
    # Visibility on public site
    is_public = db.Column(db.Boolean, default=True)
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    
    # Relationships
    stats = db.relationship('PlayerStats', backref='player', lazy=True, cascade='all, delete-orphan')
    finances = db.relationship('PlayerFinance', backref='player', lazy=True, cascade='all, delete-orphan')

class PlayerStats(db.Model):
    __tablename__ = 'player_stats'
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    season = db.Column(db.String(20), nullable=False)  # e.g., "2024-25"
    
    # Basic stats
    games_played = db.Column(db.Integer, default=0)
    goals = db.Column(db.Integer, default=0)
    assists = db.Column(db.Integer, default=0)
    yellow_cards = db.Column(db.Integer, default=0)
    red_cards = db.Column(db.Integer, default=0)
    minutes_played = db.Column(db.Integer, default=0)
    
    # Advanced stats
    shots = db.Column(db.Integer, default=0)
    shots_on_target = db.Column(db.Integer, default=0)
    passes_completed = db.Column(db.Integer, default=0)
    passes_attempted = db.Column(db.Integer, default=0)
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class PlayerFinance(db.Model):
    __tablename__ = 'player_finances'
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    
    # Financial data
    transfer_fee = db.Column(db.Float, nullable=True)  # Transfer fee paid
    annual_salary = db.Column(db.Float, nullable=True)  # Annual salary
    agent_commission = db.Column(db.Float, nullable=True)  # Agent commission percentage
    signing_bonus = db.Column(db.Float, nullable=True)  # Signing bonus
    
    # Additional costs
    training_costs = db.Column(db.Float, default=0.0)
    medical_costs = db.Column(db.Float, default=0.0)
    legal_costs = db.Column(db.Float, default=0.0)
    marketing_costs = db.Column(db.Float, default=0.0)
    other_costs = db.Column(db.Float, default=0.0)
    
    # Notes
    notes = db.Column(db.Text, nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class TeamMember(db.Model):
    __tablename__ = 'team_members'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    role = db.Column(db.String(100), nullable=False)
    bio = db.Column(db.Text, nullable=True)
    image_url = db.Column(db.String(255), nullable=True)
    order_position = db.Column(db.Integer, default=0)
    
    created_at = db.Column(db.DateTime, default=datetime.now)

class Supply(db.Model):
    __tablename__ = 'supplies'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # Equipment, Apparel, Medical, etc.
    brand = db.Column(db.String(100), nullable=True)
    description = db.Column(db.Text, nullable=True)
    unit_cost = db.Column(db.Float, nullable=False)
    quantity_in_stock = db.Column(db.Integer, default=0)
    minimum_stock = db.Column(db.Integer, default=0)
    supplier_name = db.Column(db.String(100), nullable=True)
    supplier_contact = db.Column(db.String(100), nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class PlayerSupplyAssignment(db.Model):
    __tablename__ = 'player_supply_assignments'
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    supply_id = db.Column(db.Integer, db.ForeignKey('supplies.id'), nullable=False)
    quantity_assigned = db.Column(db.Integer, nullable=False)
    assignment_date = db.Column(db.Date, nullable=False)
    return_date = db.Column(db.Date, nullable=True)
    condition_when_assigned = db.Column(db.String(50), default='New')  # New, Good, Fair, Poor
    condition_when_returned = db.Column(db.String(50), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    
    # Relationships
    player = db.relationship('Player', backref='supply_assignments')
    supply = db.relationship('Supply', backref='assignments')
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class TrainingSession(db.Model):
    __tablename__ = 'training_sessions'
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    session_date = db.Column(db.Date, nullable=False)
    session_type = db.Column(db.String(50), nullable=False)  # Individual, Group, Tactical, Physical
    trainer_name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=False)
    cost = db.Column(db.Float, nullable=False)
    session_focus = db.Column(db.String(200), nullable=True)  # What was worked on
    performance_rating = db.Column(db.Integer, nullable=True)  # 1-10 scale
    notes = db.Column(db.Text, nullable=True)
    
    # Relationship
    player = db.relationship('Player', backref='training_sessions')
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

class Contract(db.Model):
    __tablename__ = 'contracts'
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    club_name = db.Column(db.String(100), nullable=False)
    contract_type = db.Column(db.String(50), nullable=False)  # Professional, Amateur, Youth
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    monthly_salary = db.Column(db.Float, nullable=True)
    signing_bonus = db.Column(db.Float, nullable=True)
    performance_bonuses = db.Column(db.Text, nullable=True)  # JSON string with bonus structure
    termination_clause = db.Column(db.Float, nullable=True)
    agent_commission_percentage = db.Column(db.Float, nullable=True)
    contract_status = db.Column(db.String(20), default='Active')  # Active, Terminated, Expired
    renewal_option = db.Column(db.Boolean, default=False)
    contract_document_url = db.Column(db.String(255), nullable=True)
    notes = db.Column(db.Text, nullable=True)
    
    # Relationship
    player = db.relationship('Player', backref='contracts')
    
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
