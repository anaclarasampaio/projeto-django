#!/usr/bin/env python3
from django.core.management import execute_from_command_line
import os, sys
os.environ.setdefault('DJANGO_SETTINGS_MODULE','empresa.settings')
execute_from_command_line(sys.argv)
