# BASEDIR is set by <lang>/conf.py
"""
Use "-D language=<LANG>" option to build a localized sphinx document.
For example::
    sphinx-build -D language=ja -b html . _build/html
This conf.py does:
- Specify `locale_dirs` and `gettext_compact`.
- Overrides source directory as 'sphinx/doc/`.
"""
import os
import runpy
import sys

BASEDIR = os.path.dirname(os.path.abspath(__file__))
SOURCEDIR = os.path.join(BASEDIR, "wpilib-docs/wpilib-docs/source")

# Let the WPILib docs configuration import its local extensions. Only needed
# while the submodule predates the shared configuration (shared/), which finds
# its paths from the configuration file's own location.
sys.path.insert(0, SOURCEDIR)

# Run the WPILib docs configuration as its own file, so paths it finds from
# __file__ point into the submodule, then use its settings here
globals().update(
    (name, value)
    for name, value in runpy.run_path(os.path.join(SOURCEDIR, "conf.py")).items()
    if not name.startswith("__")
)

locale_dirs = [os.path.join(BASEDIR, "locale/")]
gettext_compact = False

setup_original = setup


def setup(app):
    app.srcdir = SOURCEDIR + "/"
    app.confdir = app.srcdir

    setup_original(app)
