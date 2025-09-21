# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a bulk email sending application for game promotion, built with Streamlit. It allows users to send personalized marketing emails using CSV/Excel templates with variable substitution.

## Commands

### Run the application
```bash
# Standard run with browser auto-open
python -m streamlit run app.py

# Windows batch file with process cleanup
MailSender.bat

# Local-only mode
run_local.bat
```

### Install dependencies
```bash
pip install -r requirements.txt
```

## Architecture

### Core Components

1. **app.py**: Main Streamlit application
   - Multi-tab interface for recipients, templates, preview, and sending
   - SMTP configuration in sidebar
   - Template variable substitution using `{column_name}` format
   - Session state management for data persistence

2. **credential_manager.py**: Secure credential storage
   - Encrypts SMTP credentials using Fernet encryption
   - Stores credentials in `~/.mail_sender_app/`
   - Auto-loads saved credentials on startup

### Key Features

- **Template System**: Uses regex pattern `r'\{([^}]+)\}'` to find and replace variables in email templates
- **Email Sending**: Supports Gmail, Naver, Outlook, and custom SMTP servers
- **Data Management**: Handles CSV/Excel files for recipients and templates
- **Batch Processing**: Includes test mode (single email) and bulk sending with progress tracking

### Required Data Format

**Recipients CSV/Excel:**
- Must have `email` column
- Other columns can be used as template variables

**Templates CSV/Excel:**
- Must have `subject` and `body` columns
- Additional columns for template metadata

## Configuration

- Streamlit config in `.streamlit/config.toml`
- Default port: 8501
- Runs on localhost by default