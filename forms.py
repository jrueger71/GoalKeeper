from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, TextAreaField, FloatField, DateField, SelectField, BooleanField
from wtforms.validators import DataRequired, Email, Optional, NumberRange

class PlayerForm(FlaskForm):
    name = StringField('Nombre Completo', validators=[DataRequired()])
    position = SelectField('Posición', choices=[
        ('Portero', 'Portero'),
        ('Defensa Central', 'Defensa Central'),
        ('Lateral Derecho', 'Lateral Derecho'),
        ('Lateral Izquierdo', 'Lateral Izquierdo'),
        ('Mediocampista Defensivo', 'Mediocampista Defensivo'),
        ('Mediocampista Central', 'Mediocampista Central'),
        ('Mediocampista Ofensivo', 'Mediocampista Ofensivo'),
        ('Extremo Derecho', 'Extremo Derecho'),
        ('Extremo Izquierdo', 'Extremo Izquierdo'),
        ('Delantero', 'Delantero'),
        ('Delantero Centro', 'Delantero Centro')
    ], validators=[DataRequired()])
    age = IntegerField('Edad', validators=[DataRequired(), NumberRange(min=15, max=45)])
    nationality = StringField('Nacionalidad', validators=[DataRequired()])
    height = FloatField('Altura (cm)', validators=[Optional(), NumberRange(min=150, max=220)])
    weight = FloatField('Peso (kg)', validators=[Optional(), NumberRange(min=40, max=120)])
    bio = TextAreaField('Biografía', validators=[Optional()])
    profile_image_url = StringField('URL de Imagen de Perfil', validators=[Optional()])
    
    phone = StringField('Teléfono', validators=[Optional()])
    email = StringField('Email', validators=[Optional(), Email()])
    
    current_club = StringField('Club Actual', validators=[Optional()])
    contract_start = DateField('Inicio de Contrato', validators=[Optional()])
    contract_end = DateField('Fin de Contrato', validators=[Optional()])
    
    is_public = BooleanField('Mostrar en sitio público', default=True)

class PlayerStatsForm(FlaskForm):
    season = StringField('Temporada', validators=[DataRequired()], default='2024-25')
    games_played = IntegerField('Partidos Jugados', validators=[Optional(), NumberRange(min=0)], default=0)
    goals = IntegerField('Goles', validators=[Optional(), NumberRange(min=0)], default=0)
    assists = IntegerField('Asistencias', validators=[Optional(), NumberRange(min=0)], default=0)
    yellow_cards = IntegerField('Tarjetas Amarillas', validators=[Optional(), NumberRange(min=0)], default=0)
    red_cards = IntegerField('Tarjetas Rojas', validators=[Optional(), NumberRange(min=0)], default=0)
    minutes_played = IntegerField('Minutos Jugados', validators=[Optional(), NumberRange(min=0)], default=0)
    shots = IntegerField('Disparos', validators=[Optional(), NumberRange(min=0)], default=0)
    shots_on_target = IntegerField('Disparos al Arco', validators=[Optional(), NumberRange(min=0)], default=0)
    passes_completed = IntegerField('Pases Completados', validators=[Optional(), NumberRange(min=0)], default=0)
    passes_attempted = IntegerField('Pases Intentados', validators=[Optional(), NumberRange(min=0)], default=0)

class PlayerFinanceForm(FlaskForm):
    transfer_fee = FloatField('Costo de Transferencia (USD)', validators=[Optional(), NumberRange(min=0)])
    annual_salary = FloatField('Salario Anual (USD)', validators=[Optional(), NumberRange(min=0)])
    agent_commission = FloatField('Comisión de Agente (%)', validators=[Optional(), NumberRange(min=0, max=100)])
    signing_bonus = FloatField('Bono de Firma (USD)', validators=[Optional(), NumberRange(min=0)])
    training_costs = FloatField('Costos de Entrenamiento (USD)', validators=[Optional(), NumberRange(min=0)], default=0.0)
    medical_costs = FloatField('Costos Médicos (USD)', validators=[Optional(), NumberRange(min=0)], default=0.0)
    legal_costs = FloatField('Costos Legales (USD)', validators=[Optional(), NumberRange(min=0)], default=0.0)
    marketing_costs = FloatField('Costos de Marketing (USD)', validators=[Optional(), NumberRange(min=0)], default=0.0)
    other_costs = FloatField('Otros Costos (USD)', validators=[Optional(), NumberRange(min=0)], default=0.0)
    notes = TextAreaField('Notas', validators=[Optional()])
