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

class SupplyForm(FlaskForm):
    name = StringField('Nombre del Suministro', validators=[DataRequired()])
    category = SelectField('Categoría', choices=[
        ('Equipamiento', 'Equipamiento'),
        ('Indumentaria', 'Indumentaria'),
        ('Médico', 'Médico'),
        ('Entrenamiento', 'Entrenamiento'),
        ('Nutrición', 'Nutrición'),
        ('Tecnología', 'Tecnología'),
        ('Otros', 'Otros')
    ], validators=[DataRequired()])
    brand = StringField('Marca', validators=[Optional()])
    description = TextAreaField('Descripción', validators=[Optional()])
    unit_cost = FloatField('Costo Unitario (USD)', validators=[DataRequired(), NumberRange(min=0)])
    quantity_in_stock = IntegerField('Cantidad en Stock', validators=[DataRequired(), NumberRange(min=0)])
    minimum_stock = IntegerField('Stock Mínimo', validators=[DataRequired(), NumberRange(min=0)])
    supplier_name = StringField('Nombre del Proveedor', validators=[Optional()])
    supplier_contact = StringField('Contacto del Proveedor', validators=[Optional()])

class PlayerSupplyAssignmentForm(FlaskForm):
    supply_id = SelectField('Suministro', coerce=int, validators=[DataRequired()])
    quantity_assigned = IntegerField('Cantidad Asignada', validators=[DataRequired(), NumberRange(min=1)])
    assignment_date = DateField('Fecha de Asignación', validators=[DataRequired()])
    return_date = DateField('Fecha de Devolución', validators=[Optional()])
    condition_when_assigned = SelectField('Condición al Asignar', choices=[
        ('New', 'Nuevo'),
        ('Good', 'Bueno'),
        ('Fair', 'Regular'),
        ('Poor', 'Malo')
    ], validators=[DataRequired()])
    condition_when_returned = SelectField('Condición al Devolver', choices=[
        ('', 'No devuelto aún'),
        ('New', 'Nuevo'),
        ('Good', 'Bueno'),
        ('Fair', 'Regular'),
        ('Poor', 'Malo')
    ], validators=[Optional()])
    notes = TextAreaField('Notas', validators=[Optional()])

class TrainingSessionForm(FlaskForm):
    session_date = DateField('Fecha de Entrenamiento', validators=[DataRequired()])
    session_type = SelectField('Tipo de Entrenamiento', choices=[
        ('Individual', 'Individual'),
        ('Grupal', 'Grupal'),
        ('Táctico', 'Táctico'),
        ('Físico', 'Físico'),
        ('Técnico', 'Técnico'),
        ('Psicológico', 'Psicológico')
    ], validators=[DataRequired()])
    trainer_name = StringField('Nombre del Entrenador', validators=[DataRequired()])
    location = StringField('Ubicación', validators=[Optional()])
    duration_minutes = IntegerField('Duración (minutos)', validators=[DataRequired(), NumberRange(min=15, max=480)])
    cost = FloatField('Costo (USD)', validators=[DataRequired(), NumberRange(min=0)])
    session_focus = StringField('Enfoque de la Sesión', validators=[Optional()])
    performance_rating = SelectField('Calificación de Rendimiento', choices=[
        ('', 'Sin calificación'),
        ('1', '1 - Muy Malo'),
        ('2', '2 - Malo'),
        ('3', '3 - Regular'),
        ('4', '4 - Aceptable'),
        ('5', '5 - Bueno'),
        ('6', '6 - Muy Bueno'),
        ('7', '7 - Excelente'),
        ('8', '8 - Sobresaliente'),
        ('9', '9 - Excepcional'),
        ('10', '10 - Perfecto')
    ], coerce=lambda x: int(x) if x else None, validators=[Optional()])
    notes = TextAreaField('Notas', validators=[Optional()])

class ContractForm(FlaskForm):
    club_name = StringField('Nombre del Club', validators=[DataRequired()])
    contract_type = SelectField('Tipo de Contrato', choices=[
        ('Profesional', 'Profesional'),
        ('Amateur', 'Amateur'),
        ('Juvenil', 'Juvenil'),
        ('Préstamo', 'Préstamo')
    ], validators=[DataRequired()])
    start_date = DateField('Fecha de Inicio', validators=[DataRequired()])
    end_date = DateField('Fecha de Fin', validators=[DataRequired()])
    monthly_salary = FloatField('Salario Mensual (USD)', validators=[Optional(), NumberRange(min=0)])
    signing_bonus = FloatField('Bono de Firma (USD)', validators=[Optional(), NumberRange(min=0)])
    performance_bonuses = TextAreaField('Bonos por Rendimiento', validators=[Optional()])
    termination_clause = FloatField('Cláusula de Rescisión (USD)', validators=[Optional(), NumberRange(min=0)])
    agent_commission_percentage = FloatField('Comisión del Agente (%)', validators=[Optional(), NumberRange(min=0, max=100)])
    contract_status = SelectField('Estado del Contrato', choices=[
        ('Active', 'Activo'),
        ('Terminated', 'Terminado'),
        ('Expired', 'Expirado')
    ], validators=[DataRequired()])
    renewal_option = BooleanField('Opción de Renovación')
    contract_document_url = StringField('URL del Documento del Contrato', validators=[Optional()])
    notes = TextAreaField('Notas', validators=[Optional()])
