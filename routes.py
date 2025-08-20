from flask import render_template, request, redirect, url_for, flash, session, jsonify
from flask_login import current_user
from app import app, db
from replit_auth import require_login, make_replit_blueprint
from models import Player, PlayerStats, PlayerFinance, TeamMember
from forms import PlayerForm, PlayerStatsForm, PlayerFinanceForm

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
    
    recent_players = Player.query.order_by(Player.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_players=total_players,
                         public_players=public_players,
                         total_investment=total_investment,
                         recent_players=recent_players)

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
        player = Player(
            name=form.name.data,
            position=form.position.data,
            age=form.age.data,
            nationality=form.nationality.data,
            height=form.height.data,
            weight=form.weight.data,
            bio=form.bio.data,
            profile_image_url=form.profile_image_url.data,
            phone=form.phone.data,
            email=form.email.data,
            current_club=form.current_club.data,
            contract_start=form.contract_start.data,
            contract_end=form.contract_end.data,
            is_public=form.is_public.data
        )
        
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
            stats = PlayerStats(player_id=player_id)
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
            finance = PlayerFinance(player_id=player_id)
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

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500
