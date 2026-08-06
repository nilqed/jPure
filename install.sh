#!/bin/sh

# Install kernel.json
jupyter kernelspec install ./ --name='jpure' --user
jupyter kernelspec list

# Search for Python user site 
PYUSRSITE=$(python3 -m site --user-site)

# Copy kernel and server
mkdir -p -v $PYUSRSITE/jpure
cp -v ./jpure.py $PYUSRSITE/jpure
cp -v ./ews.pure $PYUSRSITE/jpure

echo "Test: $ jupyter notebook ### then  New -> jPure"
