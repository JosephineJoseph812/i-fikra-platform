#!/bin/bash

echo "Installing Foundation packages locally..."

cd packages

# Install in editable mode for development
pip install -e domain
pip install -e application
pip install -e infrastructure
pip install -e presentation

echo "Foundation packages installed"