"""Main entry point for the application."""

import sys
from pathlib import Path

# Add src directory to Python path
backend_dir = Path(__file__).parent
src_dir = backend_dir / "src"
sys.path.insert(0, str(src_dir))

from app.setup.config.settings import settings

if __name__ == "__main__":
    import uvicorn
    # Use import string for reload to work properly
    # The src directory is already in sys.path, so we can import app.run:app
    uvicorn.run(
        "app.run:app",
        host=settings.host,
        port=settings.port,
        reload=True,
        reload_dirs=[str(src_dir)],
    )
