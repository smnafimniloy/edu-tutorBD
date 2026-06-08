"""Vercel entrypoint for EduTutor BD.

This wrapper keeps the deployed module root at ``backend/`` so imports like
``app.api`` resolve correctly when Vercel loads the function.
"""

from app.main import app, handler
