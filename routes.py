from flask import render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import current_user
from app import app, db
from replit_auth import require_login, make_replit_blueprint
from models import Player, PlayerStats, PlayerFinance, TeamMember, Supply, PlayerSupplyAssignment, TrainingSession, Contract
from forms import PlayerForm, PlayerStatsForm, PlayerFinanceForm, SupplyForm, PlayerSupplyAssignmentForm, TrainingSessionForm, ContractForm

app.register_blueprint(make_replit_blueprint(), url_prefix="/auth")

# Make session permanent
@app.before_request
def make_session_permanent():
    session.permanent = True

# Public routes
@app.route('/')
def index():
    """Homepage showing agency information and featured players"""
    featured_players = Player.query.filter_by(is_public=True).limit(6).all()
    return render_template('index.html', players=featured_players)

@app.route('/about')
def about():
    """About page with agency information and team"""
    team_members = TeamMember.query.order_by(TeamMember.order_position).all()
    return render_template('about.html', team_members=team_members)

@app.route('/players')
def players():
    """Public player profiles page"""
    search = request.args.get('search', '')
    position = request.args.get('position', '')
    
    query = Player.query.filter_by(is_public=True)
    
    if search:
        query = query.filter(Player.name.contains(search))
    
    if position:
        query = query.filter_by(position=position)
    
    players = query.all()
    positions = db.session.query(Player.position).filter_by(is_public=True).distinct().all()
    positions = [p[0] for p in positions]
    
    return render_template('players.html', 
                         players=players, 
                         positions=positions,
                         search=search,
                         selected_position=position)

@app.route('/player/<int:player_id>')
def player_detail(player_id):
    """Public player detail page"""
    player = Player.query.get_or_404(player_id)
    if not player.is_public:
        return render_template('403.html'), 403
    
    # Get latest stats
    latest_stats = PlayerStats.query.filter_by(player_id=player_id).order_by(PlayerStats.season.desc()).first()
    
    return render_template('player_detail.html', player=player, stats=latest_stats)

# Admin routes
@app.route('/admin')
@require_login
def admin_dashboard():
    """Admin dashboard with overview statistics"""
    total_players = Player.query.count()
    public_players = Player.query.filter_by(is_public=True).count()
    
    # Calculate total investment
    total_investment = 0
    for player in Player.query.all():
        finance = PlayerFinance.query.filter_by(player_id=player.id).first()
        if finance:
            investment = (finance.transfer_fee or 0) + (finance.training_costs or 0) + \
                        (finance.medical_costs or 0) + (finance.legal_costs or 0) + \
                        (finance.marketing_costs or 0) + (finance.other_costs or 0)
            total_investment += investment
    
    # Additional dashboard statistics
    total_supplies = Supply.query.count()
    low_stock_count = Supply.query.filter(Supply.quantity_in_stock <= Supply.minimum_stock).count()
    total_training_sessions = TrainingSession.query.count()
    active_contracts = Contract.query.filter_by(contract_status='Active').count()
    
    recent_players = Player.query.order_by(Player.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_players=total_players,
                         public_players=public_players,
                         total_investment=total_investment,
                         recent_players=recent_players,
                         total_supplies=total_supplies,
                         low_stock_count=low_stock_count,
                         total_training_sessions=total_training_sessions,
                         active_contracts=active_contracts)

@app.route('/admin/players')
@require_login
def admin_players():
    """Admin player management page"""
    search = request.args.get('search', '')
    position = request.args.get('position', '')
    
    query = Player.query
    
    if search:
        query = query.filter(Player.name.contains(search))
    
    if position:
        query = query.filter_by(position=position)
    
    players = query.order_by(Player.name).all()
    positions = db.session.query(Player.position).distinct().all()
    positions = [p[0] for p in positions]
    
    return render_template('admin/players.html',
                         players=players,
                         positions=positions,
                         search=search,
                         selected_position=position)

@app.route('/admin/player/add', methods=['GET', 'POST'])
@require_login
def admin_add_player():
    """Add new player"""
    form = PlayerForm()
    
    if form.validate_on_submit():
        player = Player()
        player.name = form.name.data
        player.position = form.position.data
        player.age = form.age.data
        player.nationality = form.nationality.data
        player.height = form.height.data
        player.weight = form.weight.data
        player.bio = form.bio.data
        player.profile_image_url = form.profile_image_url.data
        player.phone = form.phone.data
        player.email = form.email.data
        player.current_club = form.current_club.data
        player.contract_start = form.contract_start.data
        player.contract_end = form.contract_end.data
        player.is_public = form.is_public.data
        
        db.session.add(player)
        db.session.commit()
        
        flash('Jugador agregado exitosamente!', 'success')
        return redirect(url_for('admin_players'))
    
    return render_template('admin/player_form.html', form=form, title='Agregar Jugador')

@app.route('/admin/player/<int:player_id>/edit', methods=['GET', 'POST'])
@require_login
def admin_edit_player(player_id):
    """Edit player information"""
    player = Player.query.get_or_404(player_id)
    form = PlayerForm(obj=player)
    
    if form.validate_on_submit():
        form.populate_obj(player)
        db.session.commit()
        
        flash('Información del jugador actualizada exitosamente!', 'success')
        return redirect(url_for('admin_player_detail', player_id=player_id))
    
    return render_template('admin/player_form.html', form=form, title='Editar Jugador', player=player)

@app.route('/admin/player/<int:player_id>')
@require_login
def admin_player_detail(player_id):
    """Admin player detail page with stats and finances"""
    player = Player.query.get_or_404(player_id)
    stats = PlayerStats.query.filter_by(player_id=player_id).order_by(PlayerStats.season.desc()).all()
    finance = PlayerFinance.query.filter_by(player_id=player_id).first()
    
    return render_template('admin/player_detail.html', 
                         player=player, 
                         stats=stats, 
                         finance=finance)

@app.route('/admin/player/<int:player_id>/stats', methods=['GET', 'POST'])
@require_login
def admin_player_stats(player_id):
    """Add/Edit player statistics"""
    player = Player.query.get_or_404(player_id)
    season = request.args.get('season', '2024-25')
    
    # Check if stats exist for this season
    stats = PlayerStats.query.filter_by(player_id=player_id, season=season).first()
    
    form = PlayerStatsForm(obj=stats)
    form.season.data = season
    
    if form.validate_on_submit():
        if stats:
            form.populate_obj(stats)
        else:
            stats = PlayerStats()
            stats.player_id = player_id
            form.populate_obj(stats)
            db.session.add(stats)
        
        db.session.commit()
        flash('Estadísticas actualizadas exitosamente!', 'success')
        return redirect(url_for('admin_player_detail', player_id=player_id))
    
    return render_template('admin/player_stats_form.html', 
                         form=form, 
                         player=player, 
                         season=season)

@app.route('/admin/player/<int:player_id>/finance', methods=['GET', 'POST'])
@require_login
def admin_player_finance(player_id):
    """Add/Edit player financial information"""
    player = Player.query.get_or_404(player_id)
    finance = PlayerFinance.query.filter_by(player_id=player_id).first()
    
    form = PlayerFinanceForm(obj=finance)
    
    if form.validate_on_submit():
        if finance:
            form.populate_obj(finance)
        else:
            finance = PlayerFinance()
            finance.player_id = player_id
            form.populate_obj(finance)
            db.session.add(finance)
        
        db.session.commit()
        flash('Información financiera actualizada exitosamente!', 'success')
        return redirect(url_for('admin_player_detail', player_id=player_id))
    
    return render_template('admin/player_finance_form.html', 
                         form=form, 
                         player=player)

@app.route('/admin/player/<int:player_id>/delete', methods=['POST'])
@require_login
def admin_delete_player(player_id):
    """Delete player"""
    player = Player.query.get_or_404(player_id)
    db.session.delete(player)
    db.session.commit()
    
    flash('Jugador eliminado exitosamente!', 'success')
    return redirect(url_for('admin_players'))

# Supply Management Routes
@app.route('/admin/supplies')
@require_login
def admin_supplies():
    """Supply management page"""
    supplies = Supply.query.order_by(Supply.name).all()
    low_stock_supplies = Supply.query.filter(Supply.quantity_in_stock <= Supply.minimum_stock).all()
    
    return render_template('admin/supplies.html', 
                         supplies=supplies, 
                         low_stock_supplies=low_stock_supplies)

@app.route('/admin/supply/add', methods=['GET', 'POST'])
@require_login
def admin_add_supply():
    """Add new supply"""
    form = SupplyForm()
    
    if form.validate_on_submit():
        supply = Supply()
        supply.name = form.name.data
        supply.category = form.category.data
        supply.brand = form.brand.data
        supply.description = form.description.data
        supply.unit_cost = form.unit_cost.data
        supply.quantity_in_stock = form.quantity_in_stock.data
        supply.minimum_stock = form.minimum_stock.data
        supply.supplier_name = form.supplier_name.data
        supply.supplier_contact = form.supplier_contact.data
        
        db.session.add(supply)
        db.session.commit()
        
        flash('Suministro agregado exitosamente!', 'success')
        return redirect(url_for('admin_supplies'))
    
    return render_template('admin/supply_form.html', form=form, title='Agregar Suministro')

@app.route('/admin/supply/<int:supply_id>/edit', methods=['GET', 'POST'])
@require_login
def admin_edit_supply(supply_id):
    """Edit supply"""
    supply = Supply.query.get_or_404(supply_id)
    form = SupplyForm(obj=supply)
    
    if form.validate_on_submit():
        form.populate_obj(supply)
        db.session.commit()
        
        flash('Suministro actualizado exitosamente!', 'success')
        return redirect(url_for('admin_supplies'))
    
    return render_template('admin/supply_form.html', form=form, title='Editar Suministro', supply=supply)

@app.route('/admin/player/<int:player_id>/supplies', methods=['GET', 'POST'])
@require_login
def admin_player_supplies(player_id):
    """Manage player supply assignments"""
    player = Player.query.get_or_404(player_id)
    form = PlayerSupplyAssignmentForm()
    
    # Populate supply choices
    supplies = Supply.query.filter(Supply.quantity_in_stock > 0).all()
    form.supply_id.choices = [(s.id, f"{s.name} - {s.category} (Stock: {s.quantity_in_stock})") for s in supplies]
    
    if form.validate_on_submit():
        assignment = PlayerSupplyAssignment()
        assignment.player_id = player_id
        assignment.supply_id = form.supply_id.data
        assignment.quantity_assigned = form.quantity_assigned.data
        assignment.assignment_date = form.assignment_date.data
        assignment.return_date = form.return_date.data
        assignment.condition_when_assigned = form.condition_when_assigned.data
        assignment.condition_when_returned = form.condition_when_returned.data
        assignment.notes = form.notes.data
        
        # Update supply stock
        supply = Supply.query.get(form.supply_id.data)
        supply.quantity_in_stock -= form.quantity_assigned.data
        
        db.session.add(assignment)
        db.session.commit()
        
        flash('Suministro asignado exitosamente!', 'success')
        return redirect(url_for('admin_player_detail', player_id=player_id))
    
    assignments = PlayerSupplyAssignment.query.filter_by(player_id=player_id).order_by(PlayerSupplyAssignment.assignment_date.desc()).all()
    
    return render_template('admin/player_supplies.html', 
                         form=form, 
                         player=player, 
                         assignments=assignments)

# Training Session Routes
@app.route('/admin/player/<int:player_id>/training', methods=['GET', 'POST'])
@require_login
def admin_player_training(player_id):
    """Manage player training sessions"""
    player = Player.query.get_or_404(player_id)
    form = TrainingSessionForm()
    
    if form.validate_on_submit():
        session = TrainingSession()
        session.player_id = player_id
        session.session_date = form.session_date.data
        session.session_type = form.session_type.data
        session.trainer_name = form.trainer_name.data
        session.location = form.location.data
        session.duration_minutes = form.duration_minutes.data
        session.cost = form.cost.data
        session.session_focus = form.session_focus.data
        session.performance_rating = form.performance_rating.data
        session.notes = form.notes.data
        
        db.session.add(session)
        db.session.commit()
        
        flash('Sesión de entrenamiento registrada exitosamente!', 'success')
        return redirect(url_for('admin_player_detail', player_id=player_id))
    
    training_sessions = TrainingSession.query.filter_by(player_id=player_id).order_by(TrainingSession.session_date.desc()).all()
    
    return render_template('admin/player_training.html', 
                         form=form, 
                         player=player, 
                         training_sessions=training_sessions)

# Contract Management Routes
@app.route('/admin/player/<int:player_id>/contracts', methods=['GET', 'POST'])
@require_login
def admin_player_contracts(player_id):
    """Manage player contracts"""
    player = Player.query.get_or_404(player_id)
    form = ContractForm()
    
    if form.validate_on_submit():
        contract = Contract()
        contract.player_id = player_id
        contract.club_name = form.club_name.data
        contract.contract_type = form.contract_type.data
        contract.start_date = form.start_date.data
        contract.end_date = form.end_date.data
        contract.monthly_salary = form.monthly_salary.data
        contract.signing_bonus = form.signing_bonus.data
        contract.performance_bonuses = form.performance_bonuses.data
        contract.termination_clause = form.termination_clause.data
        contract.agent_commission_percentage = form.agent_commission_percentage.data
        contract.contract_status = form.contract_status.data
        contract.renewal_option = form.renewal_option.data
        contract.contract_document_url = form.contract_document_url.data
        contract.notes = form.notes.data
        
        db.session.add(contract)
        db.session.commit()
        
        flash('Contrato registrado exitosamente!', 'success')
        return redirect(url_for('admin_player_detail', player_id=player_id))
    
    contracts = Contract.query.filter_by(player_id=player_id).order_by(Contract.start_date.desc()).all()
    
    return render_template('admin/player_contracts.html', 
                         form=form, 
                         player=player, 
                         contracts=contracts)

@app.route('/admin/training-overview')
@require_login
def admin_training_overview():
    """Training overview dashboard"""
    # Get training statistics
    total_sessions = TrainingSession.query.count()
    total_training_cost = db.session.query(db.func.sum(TrainingSession.cost)).scalar() or 0
    avg_session_duration = db.session.query(db.func.avg(TrainingSession.duration_minutes)).scalar() or 0
    
    # Recent training sessions
    recent_sessions = TrainingSession.query.order_by(TrainingSession.session_date.desc()).limit(10).all()
    
    # Training by type
    session_types = db.session.query(
        TrainingSession.session_type, 
        db.func.count(TrainingSession.id).label('count')
    ).group_by(TrainingSession.session_type).all()
    
    return render_template('admin/training_overview.html',
                         total_sessions=total_sessions,
                         total_training_cost=total_training_cost,
                         avg_session_duration=avg_session_duration,
                         recent_sessions=recent_sessions,
                         session_types=session_types)

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500
