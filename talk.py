import subprocess
import select

proc = subprocess.Popen(["bash", "right.sh"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

def ask_bot(proc, message):
    try:
        proc.stdin.write(f"{message}\n")
        proc.stdin.flush()
        ready, _, _ = select.select([proc.stdout], [], [], 1.0)
        if ready:
            reply = proc.stdout.readline()
            if reply != "":
                return reply.strip()
            else:
                return "DEAD"
        else:
            return "TIMEOUT"
    except BrokenPipeError:
        return "DEAD"

for tick in range(3):
    message = ask_bot(proc, f"TICK {tick}")
    print(message)
proc.kill()

