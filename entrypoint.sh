#!/bin/bash
set -e

# Kill stale Xvfb if it exists
pkill Xvfb || true
rm -f /tmp/.X99-lock /tmp/.X11-unix/X99


# Create empty Xauthority file to avoid Xlib errors
touch ~/.Xauthority
export XAUTHORITY=~/.Xauthority
export DISPLAY=:99

# Start Xvfb
Xvfb :99 -screen 0 1920x1080x24 &

# Wait for Xvfb to be ready
for i in {1..10}; do
	if [ -e /tmp/.X11-unix/X99 ]; then
		break
	fi
	echo "Waiting for Xvfb to be ready..."
	sleep 0.5
done

# Start fluxbox window manager
fluxbox &
sleep 1

# Start the application
#exec bash
exec uvicorn src.main:app --host 0.0.0.0 --port 8001 --reload