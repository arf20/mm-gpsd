#!/bin/sh

mmcli -m any --location-enable-3gpp
mmcli -m any --location-enable-gps-nmea
mmcli -m any --location-enable-gps-raw
mmcli -m any --location-set-enable-signal

sleep 1

python3 mm-nmea.py &
sleep 1
socat UDP-LISTEN:60000 - | /sbin/gpsd -N /dev/stdin

