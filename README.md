# mm-gpsd

Connect ModemManager GPS location to gpsd

## Dependencies

```
gi (ModemManager)
gio
glib
gobject
```

## Usage

```
./mm-gpsd.sh
```

## Function

The script sets up gps location in ModemManager, launches the python script and
launches gpsd

The python script reads the raw NMEA messages from NetworkManager with its Glib IO
API and sends it to local UDP port 60000

The bash script uses socat to cat UDP port 60000 to stdout and pipes it to gpsd stdin

This is so other applications can read NMEA from port 60000

