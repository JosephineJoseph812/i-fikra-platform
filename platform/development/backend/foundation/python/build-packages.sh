#!/bin/bash

echo "Building Python Foundation packages..."

cd packages

# Build each foundation package
for package in foundation_domain foundation_application foundation_infrastructure foundation_presentation; do
    echo "Building $package..."
    cd $package
    python -m build
    cd ..
done

echo "Foundation packages built successfully"
echo "Packages available in: $(pwd)/*/dist"