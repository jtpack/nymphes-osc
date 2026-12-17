"""
Capture the parameter values of the 49 factory presets from a connected
Nymphes, and write them into FactoryPresets.py as the reference copies
used to name matching preset slots.

Only run this with a Nymphes whose factory slots still hold the original
factory presets. Close anything else using the Nymphes's MIDI ports
first (such as a running nymphes-osc).

Usage:
    python -m nymphes_midi.capture_factory_presets [module_path]

module_path defaults to the FactoryPresets.py next to this file.
"""

import re
import sys
import time
import logging
import tempfile
from pathlib import Path

from nymphes_midi.NymphesMIDI import NymphesMIDI
from nymphes_midi.NymphesPreset import NymphesPreset
from nymphes_midi.FactoryPresets import NAMES


CONNECT_TIMEOUT_SEC = 15
DUMP_TIMEOUT_SEC = 60

BEGIN_MARKER = '# BEGIN CAPTURED VALUES (written by capture_factory_presets)'
END_MARKER = '# END CAPTURED VALUES'


def capture_factory_presets():
    """
    Connect to the first Nymphes found and wait for its full preset dump.
    :return: A dict with (bank_name, preset_number) keys and NymphesPreset values
    """
    with tempfile.TemporaryDirectory() as presets_directory:
        nymphes = NymphesMIDI(
            notification_callback_function=lambda name, value: None,
            log_level=logging.WARNING,
            presets_directory_path=presets_directory
        )

        # NymphesMIDI connects to the first Nymphes it detects, then
        # requests a full preset dump a moment later
        print('Waiting for a Nymphes...')
        deadline = time.time() + CONNECT_TIMEOUT_SEC
        while not nymphes.nymphes_connected:
            if time.time() > deadline:
                raise RuntimeError('No Nymphes was found')
            nymphes.update()
            time.sleep(0.01)

        print('Nymphes connected. Waiting for the factory presets...')
        deadline = time.time() + DUMP_TIMEOUT_SEC
        while True:
            nymphes.update()
            factory = {
                (bank_name, preset_number): preset_object
                for (preset_type, bank_name, preset_number), preset_object
                in (nymphes.all_presets_dict or {}).items()
                if preset_type == 'factory'
            }
            if len(factory) == len(NAMES):
                # Let any remaining messages arrive
                for _ in range(50):
                    nymphes.update()
                    time.sleep(0.01)
                return factory
            if time.time() > deadline:
                raise RuntimeError(f'Only {len(factory)} of {len(NAMES)} factory presets arrived')
            time.sleep(0.01)


def captured_values_source(factory_presets):
    """
    The Python source for PARAM_NAMES and VALUES.
    """
    param_names = NymphesPreset.all_param_names()

    lines = [
        BEGIN_MARKER,
        '',
        '# The parameter names, in the order of each tuple in VALUES.',
        'PARAM_NAMES = (',
    ]
    lines += [f'    {name!r},' for name in param_names]
    lines += [
        ')',
        '',
        '# The parameter values of each factory preset, in the order of',
        '# PARAM_NAMES. The key is (bank_name, preset_number).',
        'VALUES = {',
    ]
    for key in sorted(factory_presets):
        preset_object = factory_presets[key]
        values = [preset_object.get_value(name) for name in param_names]
        lines.append(f'    {key!r}: ({", ".join(repr(v) for v in values)}),  # {NAMES.get(key, "")}')
    lines += [
        '}',
        '',
        END_MARKER,
    ]
    return '\n'.join(lines)


def write_module(module_path, factory_presets):
    source = Path(module_path).read_text()
    pattern = re.compile(re.escape(BEGIN_MARKER) + '.*?' + re.escape(END_MARKER), re.DOTALL)
    if not pattern.search(source):
        raise RuntimeError(f'{module_path} has no captured values section')
    replacement = captured_values_source(factory_presets)
    Path(module_path).write_text(pattern.sub(lambda match: replacement, source))


def main():
    module_path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / 'FactoryPresets.py'
    try:
        factory_presets = capture_factory_presets()
        write_module(module_path, factory_presets)
    except Exception as e:
        print(f'Failed: {e}')
        return 1
    print(f'Wrote {len(factory_presets)} factory presets to {module_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
