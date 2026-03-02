import gi
gi.require_version('ModemManager', '1.0')
from gi.repository import Gio, GLib, GObject, ModemManager
import time
import os
import os.path
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sendaddr = ('127.0.0.1', 60000)

connection = Gio.bus_get_sync(Gio.BusType.SYSTEM, None)
manager = ModemManager.Manager.new_sync(
	connection, Gio.DBusObjectManagerClientFlags.DO_NOT_AUTO_START, None)
if not manager.get_name_owner():
	sys.stderr.write('ModemManager not found in bus\n')
	sys.exit(2)

obj = manager.get_objects()[0]

while True:
	location = obj.get_modem_location()
	nmea = location.get_gps_nmea_sync()
	if nmea is not None:
		traces = nmea.get_traces()
		for trace in traces:
			sock.sendto(bytes(trace + "\r\n", "utf-8"), sendaddr)
			print(trace + "\r\n", end='')
	#client.sendall(bytes("test\n", "utf-8"))
	time.sleep(1)

