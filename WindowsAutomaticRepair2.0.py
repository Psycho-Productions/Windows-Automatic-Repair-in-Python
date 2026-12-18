import itertools
import sys
import time


def windowsAutoRepair():
    spinner = itertools.cycle(['-', '/', '|', '\\'])

    # Loop 600 times at 0.5s per frame = 300 seconds (5 minutes)
    for _ in range(1200):
        sys.stdout.write(f'\rAttempting automatic repair... {next(spinner)}')
        sys.stdout.flush()
        time.sleep(0.2)

    # Overwrite the spinning line with the final message
    sys.stdout.write('\rAutomatic repair attempt failed, go do it yourself   \n')


windowsAutoRepair()
