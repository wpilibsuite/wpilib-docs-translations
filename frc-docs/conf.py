"""
Translated build of the FRC docs.

Use "-D language=<LANG>" option to build a localized sphinx document.
For example::
    sphinx-build -D language=ja -b html frc-docs _build/html
Pages that are in both the FRC and WPILib docs are translated once, in ../locale.
"""
import os
import runpy

BASEDIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCEDIR = os.path.join(BASEDIR, "wpilib-docs/frc-docs/source")

# Run the FRC docs configuration as its own file, so paths it finds from
# __file__ point into the submodule, then use its settings here
globals().update(
    (name, value)
    for name, value in runpy.run_path(os.path.join(SOURCEDIR, "conf.py")).items()
    if not name.startswith("__")
)

locale_dirs = [
    os.path.join(BASEDIR, "frc-docs/locale/"),
    os.path.join(BASEDIR, "locale/"),
]
gettext_compact = False

setup_original = setup


def setup(app):
    app.srcdir = SOURCEDIR + "/"
    app.confdir = app.srcdir

    setup_original(app)
