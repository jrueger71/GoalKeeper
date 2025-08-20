# Overview

This is a Flask-based web application for "Nueva Fútbol Chile SpA," a Chilean football talent agency specializing in player representation and development. The system provides both public-facing pages showcasing players and an administrative backend for managing player profiles, statistics, and financial data.

The application serves as a comprehensive platform for football talent management, featuring player profiles, statistics tracking, and contract management. It includes authentication via Replit Auth and supports both Spanish-language public content and administrative functionality.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 with Flask for server-side rendering
- **CSS Framework**: Bootstrap 5.3.0 for responsive design and UI components  
- **JavaScript**: Vanilla JavaScript for interactive functionality
- **Icon Library**: Font Awesome 6.4.0 for icons throughout the interface
- **Styling**: Custom CSS with CSS variables for consistent theming and Spanish football aesthetic

## Backend Architecture
- **Web Framework**: Flask with modular structure separating routes, models, and forms
- **Database ORM**: SQLAlchemy with Flask-SQLAlchemy extension
- **Authentication**: Replit Auth integration with OAuth2 flow using Flask-Dance
- **Session Management**: Flask sessions with permanent session configuration
- **Form Handling**: WTForms with Flask-WTF for form validation and CSRF protection
- **Middleware**: ProxyFix for handling reverse proxy headers (HTTPS support)

## Database Schema
- **Users Table**: Required for Replit Auth integration with user profile data
- **OAuth Table**: Required for Replit Auth token storage and session management
- **Players Table**: Core entity storing player information, contact details, and club data
- **PlayerStats Table**: Season-based statistics tracking (goals, assists, cards, etc.)
- **PlayerFinance Table**: Financial information including transfer fees
- **TeamMember Table**: Agency team member profiles for the about page

## Authentication & Authorization
- **Replit Auth**: Primary authentication system using OAuth2 flow
- **Flask-Login**: Session management and user state handling
- **Custom Storage**: UserSessionStorage class for managing OAuth tokens per browser session
- **Admin Protection**: Route-level authentication decorators for administrative functions

## Application Structure
- **Modular Design**: Separated concerns with dedicated files for routes, models, forms, and auth
- **Public Routes**: Homepage, about page, and player showcase without authentication
- **Admin Routes**: Protected administrative interface for player management
- **Form Classes**: Structured form definitions for player data, statistics, and finances
- **Template Hierarchy**: Base template with consistent navigation and responsive layout

# External Dependencies

## Core Framework Dependencies
- **Flask**: Web framework with SQLAlchemy integration
- **Flask-SQLAlchemy**: Database ORM and connection management
- **Flask-Login**: User session management
- **Flask-Dance**: OAuth2 integration for Replit Auth
- **WTForms/Flask-WTF**: Form handling and validation with CSRF protection

## Frontend Dependencies  
- **Bootstrap 5.3.0**: CSS framework loaded via CDN
- **Font Awesome 6.4.0**: Icon library loaded via CDN
- **Custom CSS**: Application-specific styling with Spanish football theme

## Authentication Integration
- **Replit Auth**: OAuth2 authentication provider
- **JWT**: Token handling for authentication flow
- **SQLAlchemy Models**: Required User and OAuth models for Replit Auth compatibility

## Database Configuration
- **Environment Variables**: DATABASE_URL for database connection string
- **Connection Pooling**: Configured with pool_recycle and pool_pre_ping for connection reliability
- **Session Management**: SESSION_SECRET environment variable for Flask sessions

## Deployment Configuration
- **WSGI Configuration**: ProxyFix middleware for reverse proxy compatibility
- **Environment Variables**: DATABASE_URL and SESSION_SECRET for production deployment
- **Debug Mode**: Configurable debug settings for development vs production