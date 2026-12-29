#!/bin/bash
timeout ${T:-110} xvfb-run -a -s "-screen 0 800x600x24" python3 "$@" 2>&1 | grep -v "^LOG\|^exec"
