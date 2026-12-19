import itertools
import sys
import time


def windowsAutoRepair():
    spinner = itertools.cycle(['-', '/', '|', '\\'])

    for _ in range(1200):
        sys.stdout.write(f'\rAttempting automatic repair... {next(spinner)}')
        sys.stdout.flush()
        time.sleep(0.2)

    sys.stdout.write('\rAutomatic repair attempt failed, go do it yourself   \n')


windowsAutoRepair()
