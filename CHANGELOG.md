- Added /preset_fingerprint, which lets clients tell whether a preset slot's settings have changed since they last saw it, even after nymphes-osc has been restarted.
- Each server now writes its own log file, named after its port (ie: log-1237.txt), instead of all sharing log.txt. The log from the last time the port was used is kept as log-1237-previous.txt.
- Added the --exit_when_stdin_closes argument, so that a program that starts nymphes-osc can make sure it doesn't keep running without it.
- Added /clear_current_preset, which clients can send before replacing all parameters with their own, so that the last loaded preset is no longer reported as the current one.
- Added /clear_unsaved_changes, which clients can send after setting parameters that should not count as unsaved changes (ie: when opening a project). Clients are sent /unsaved_changes_cleared, or /parameters_unknown if some parameters are missing.
- Increased the OSC receive buffer size, so that messages are less likely to be lost when a client sends many at once. Clients can also send them in OSC bundles.
- nymphes-osc no longer loads the init preset, or any other, when it first connects to Nymphes. It waits for a client to request what it wants, such as by loading a preset or sending all of its parameters.
  - Added /parameters_unknown, which tells clients that Nymphes' current parameters are not known. It is sent instead of the parameters when a client registers, and when Nymphes connects.
  - Until all parameters are known, the current settings can't be saved to a preset slot or file.
- If Nymphes is disconnected and reconnected, it is now sent the current settings, including any unsaved changes, rather than the init preset. Clients are sent the current preset's message (/loaded_preset, /loaded_file or /loaded_init_file), all parameters, and /unsaved_changes if there are unsaved changes.
- Fixed bug where LFO2's wave, delay and fade were stored in LFO1's fields of the preset. Changing one LFO's setting changed the other's, presets from Nymphes showed LFO1's values for LFO2, and presets sent to Nymphes had the wrong values. Preset files saved before this fix may have LFO1's values for LFO2's wave, delay and fade, and need to be saved again from a preset slot. The reference copies in FactoryPresets.py have been updated.
- Added /preset_matches_factory_preset, which tells clients which factory preset each preset slot matches, named as in the Nymphes user manual, using reference copies of the factory presets in nymphes_midi/FactoryPresets.py. Run `python -m nymphes_midi.capture_factory_presets` with a Nymphes connected to capture them.
- Added /preset_matches_file, which tells clients which preset file in the presets directory each preset slot matches (all parameters equal), so slots can be shown with a file's name. Slots saved to or loaded from a file now also update the stored copy of that slot.
- When an OSC client registers while a Nymphes is connected, it is now told which preset is loaded, using the same message it would have received when the preset was loaded (/loaded_preset, /loaded_file or /loaded_init_file), followed by /unsaved_changes if there are unsaved changes
- When an OSC client registers while a Nymphes is connected, it now gets /received_preset_dump_from_nymphes for each preset slot Nymphes has sent a dump for, so clients that register later can tell which slots are empty
- Fixed bug where /unsaved_changes could be sent while receiving parameters from a newly-recalled preset
- Removed arguments for enabling/disabling autoconnect to first detected Nymphes
  - Now we automatically connect to the first detected Nymphes
  - If we are already connected to a Nymphes and another one is detected, we do not connect to it.
- Fixed bug where NymphesOSC didn't support poly_aftertouch message from NymphesMIDI


## v1.0.3

- Added /heartbeat message, which is sent to all registered OSC clients every 0.5 seconds to let them know that the nymphes-osc server is still up
- Improved logging of log levels (now shows string instead of number)
- OSC clients are automatically unregistered if they become unreachable
- MIDI over OSC functionality added
- Improved handling of OSC messages that couldn't be sent to clients (because they are unreachable or an error occurs)
- Some INFO logs are now DEBUG in order to keep logging easier to read
- Replaced netifaces package requirement with ifaddr
- Made pyinstaller an optional requirement
- Made it possible to specify nymphes-osc data folder using an environment variable, which will help when running on Akai MPC


## v1.0.2

- Message logging improved when a MIDI CC is received from Nymphes on an unexpected channel.
- Fixed bug in NymphesOSC _get_local_ip_address which could cause a crash
- Added utilities module to nymphes_osc
- Added ability to connect to the first detected Nymphes and set it as the default
- Added /connect_first_detected_nymphes OSC message
- Fixed bug where an attempt would be made to connect even if there were no detected Nymphes ports
- Removed the colon between names and values wherever they are logged
  - This is to better align with the way they are actually sent as OSC messages
- Small change to log message when starting OSC server to make the message a little less confusing
- Now OSC server default host is 0.0.0.0, so we receive messages on all available network hosts
- Added project script to pyproject.toml so nymphes-osc can easily be run from the command line
- Fixed bugs where incorrect OSC messages were being sent on midi port detect and connect
- Now all Nymphes parameters received from OSC clients are echoed back out to all clients (including the original sender)


## v1.0.1

- Windows is now supported (experimentally)
  - Now python-rtmidi is only installed automatically if the platform is not Windows
    - On Windows we need to download python-rtmidi source so we can increase the max midi input message size and then compile it ourselves
  - Updated README with Windows installation instructions
  - Added exception handling when sending MIDI messages, as this seems to happen on Windows
- Added /mod_source to the README, as it was previously undocumented
- NymphesOSC sends /mod_source when it receives MIDI CC #30 from Nymphes, but it wasn't documented


## v0.2.7

- Fixed bug where MIDI Program Change messages above 97 were being accepted and then causing a crash
  - Now these are ignored.


## v0.2.6

- Fixed bug where unsaved changes flag was not being reset after saving to a preset slot


## v0.2.5-beta

- Fixed bug: After importing a sysex file, the last file was being loaded instead of the first


## v0.2.4-beta

- Fixed bug where only preset files with a lowercase file extension could be loaded
  - Now both .txt and .TXT file will be accepted
- Did the same for .syx and .SYX files


## v0.2.3-beta

- Fixed a bug that was causing LFO2 type and key sync to not be set when loading a preset file or when using fine mode
  - It was a typo
    - LFO1 was being set instead


## v0.2.2-beta

- Finally discovered the nature of a strange voice mode behavior that I first noticed a few months ago: When sending a preset to Nymphes via SYSEX, if the voice mode was set to 3 (TRI), we would actually hear three voices, which is wrong. And if voice mode was set to 4 (DUO), then we would hear two voices, which also is wrong.
  - Turns out the order of these two modes is reversed in the protobuf definition (preset_pb2.pyi)
    - In the protobuf definition, they refer to these modes as uni_3 and uni_2, which would be the same as DUO and TRI, respectively, not the other way around
  - Now we compensate for this when sending and receiving SYSEX, and everything behaves as it should


## v0.2.1-beta

- Created new preset file version (v2.0.0), which removes all rows that aren't actual preset parameters
  - We weren't doing anything with those rows anyways
  - I didn't want people to who edit those values to be frustrated when nothing happens


## v0.2.0-beta

- Fixed bug where /loaded_preset_dump_from_midi_input_port and /saved_preset_dump_from_midi_input_port_to_preset OSC messages were not being sent with the MIDI port name
- Added virtual MIDI ports on macOS so that DAWs can directly communicate via MIDI with nymphes-osc
- Added separate feedback suppression time for SYSEX messages, as they appear to sometimes be echoed back after a very long delay (many seconds) 


## v0.1.9-beta

- Added MIDI feedback suppression, to prevent feedback from connected MIDI outputs and inputs
  - When enabled (the default), MIDI inputs ignore any copies they receive of MIDI messages recently sent to connected MIDI outputs
    - By default, "recent" is defined as 0.1 seconds
- Added support for .syx files that contain more than one Nymphes preset (as separate SYSEX messages)
- Fixed bug that would cause Exception if a program change message is received from a MIDI input port without ever having received a bank MSB message to change the current preset type from None.
- Added reception of polyphonic aftertouch messages
- Fixed bug where MIDI CC messages with incorrect ranges for a Nymphes preset parameter would raise an Exception
- Fixed bug in legato MIDI CC handling (CC 68):
  - Nymphes uses MIDI CC value 127 to enable legato, but protobuf preset has it as bool, so its values are 0 or 1
  - Now we handle legato specially
- Updated version in pyproject.toml
  - Wasn't doing this before


## v0.1.8-beta

- Added support for loading .syx SYSEX files
- Added /error for sending error messages to clients, separate from status messages


## v0.1.7-beta

- Moved logs to ~/Library/Application Support/nymphes-osc on macOS


## v0.1.6-beta

- Discovered that chord semitone values can be negative
  - Adjusted range to -127 to 127
- Renamed chords to better match what is written in the Nymphes Manual. Now the seven normal chords are named 1 through 7, and the default chord is chord 0.
  - All old preset files are incompatible unless you rename the chords to match
- Turns out Nymphes actually sends a value of 127 when legato is enabled, not 1 as indicated in the Nymphes manual
  - Now we do the same


## v0.1.5-beta

- Bugfix: MSB and Program Change messages received on MIDI Input ports were not triggering /loaded_preset.


## v0.1.4-beta

- Now we receive aftertouch messages on all channels in order to facilitate MPE
  - This means that the /aftertouch OSC message sent out reflects the most recent channel aftertouch message received, regardless of channel.


## v0.1.3-beta

- Now a notification is generated when the Nymphes MIDI channel changes
- Added a nymphes_midi_channel_changed MidiConnectionEvent
