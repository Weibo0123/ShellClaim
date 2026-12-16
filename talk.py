import subprocess

proc = subprocess.Popen(["bash", "right.sh"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

for tick in range(3):
    proc.stdin.write(f"TICK {tick}\n")
    proc.stdin.flush()
    reply = proc.stdout.readline()
    print("bot said:", repr(reply))
proc.kill()