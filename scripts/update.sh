#!/bin/sh
# update transifex pot and local po files

set -ex

LANG_TO_PULL=${1:-'fr_CA,es_MX,zh_CN,tr_TR,he_IL,pt,ja'}
LANG_MAP='es_MX: es, fr_CA: fr, he_IL: he, tr_TR: tr'
MAINPROJECT=wpilib-docs
# The WPILib docs project inside the wpilib-docs submodule
DOCS_DIR=wpilib-docs/wpilib-docs
FRC_DOCS_DIR=wpilib-docs/frc-docs
ORGANIZATION=wpilib

# Set working directory to repo root
cd `dirname $0`/..

# Create POT Files
uv run --project wpilib-docs sphinx-build -T -b gettext $DOCS_DIR/source locale/pot
uv run --project wpilib-docs sphinx-build -T -b gettext $FRC_DOCS_DIR/source frc-docs/locale/pot

# Pages in both sites are translated once, through the WPILib docs resources
(cd locale/pot && find . -name '*.pot' -exec rm -f ../../frc-docs/locale/pot/{} \;)

# Update .tx/config
rm .tx/config
uvx sphinx-intl create-txconfig
echo "lang_map = ${LANG_MAP}" >> .tx/config
uvx sphinx-intl update-txconfig-resources -p locale/pot -d locale --transifex-project-name $MAINPROJECT --transifex-organization-name $ORGANIZATION
uvx sphinx-intl update-txconfig-resources -p frc-docs/locale/pot -d frc-docs/locale --transifex-project-name $MAINPROJECT --transifex-organization-name $ORGANIZATION

# Push and pull from Transifex. It is important to push then pull!
# If you pull then push, the PO files will contain out of date strings.
if [ "$CI" = true ]
then
    tx push --source --skip
fi
tx pull -l $LANG_TO_PULL --mode onlyreviewed --use-git-timestamps
