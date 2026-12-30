
import subprocess

router_ip = "192.168.1.1"

result = subprocess.run(
    ["ping", "-c", "1", "-W", "2", router_ip],
    capture_output=True,
    text=True
)

if result.returncode == 0:
    print("Router is reachable!")
else:
    print("Router did not respond.")

a = 0

c = 9 

j = 8


b = 10

