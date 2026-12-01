#!/bin/sh
# Exit 0 when touching windows correctly do NOT overlap, 1 when they do. 
PYTHONPATH=src python3 -c "
import sys
sys.path.insert(0, 'src')
from tarn.schedule import Window, overlaps
bad = overlaps(Window('B1', 0, 60), Window('B1', 60, 60))
sys.exit(1 if bad else 0)
"
