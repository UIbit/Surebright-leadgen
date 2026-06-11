#!/usr/bin/env python
import subprocess
import sys
import os

# Set the working directory
os.chdir(r'C:\Users\91921\Downloads\surebright-prototype')

# Add the venv site-packages to Python path FIRST
venv_site_packages = r'C:\Users\91921\Downloads\surebright-prototype\.venv\Lib\site-packages'
sys.path.insert(0, venv_site_packages)

# Now run streamlit
import streamlit.cli as cli
sys.argv = ['streamlit', 'run', 'app.py']
cli.main()
