# nymphes-osc

### A command-line application which provides full control of the Dreadbox Nymphes synthesizer, via OSC (Open Sound Control) messages.
### Written in python

# Why did I make this?
I have a Dreadbox Nymphes synthesizer, and I love it. Its huge and real sound continues to surprise and delight me even after owning it for a couple of years. The modulation matrix is immense, and every time I play with it I'm impressed with what I hear.

Early experiments with MIDI controlling the Nymphes led to this project. 
- I wanted a way to view all of Nymphes' parameters when I recall a preset, including the modulation matrix and chord settings. I felt that if I could really dig into the details of a preset, amazing things might happen. 
- I wanted to be able to load and save presets as files, and to be able to share them. 
- I also wanted a way to easily pass messages from USB MIDI controllers to Nymphes. 
- Along the way, I learned that most parameters are controllable using greater than 0-127 integer resolution using SYSEX, so I also wanted to be able to take advantage of this. 

# What is nymphes-osc?
nymphes-osc is a command-line application. It detects and manages a USB MIDI connection with the Nymphes synthesizer and handles all of the complexity of using the right kinds of MIDI messages for each parameter, and it acts as an OSC server, allowing clients to send and receive OSC messages to control the Nymphes and be informed of all of its parameters.

# Why OSC?
- OSC is a well-established standard at this point, and many powerful tools exist
   - You can use an app like TouchOSC to create your own custom GUI with no coding required.
   - If you want to go lower-level, it is (relatively) easy to write a python application that speaks OSC and provides a completely custom GUI that fits your needs exactly.
- OSC is network-based, so messages can be exchanged by devices anywhere on the network. Here are a few possibilities:
   - Connect Nymphes and your USB MIDI controllers to a Raspberry Pi running nymphes-osc. Control it from an iPad running TouchOSC
   - Use a touchscreen with the Raspberry Pi
   - Run everything on a laptop, alongside a DAW and other music applications
   - Build a microcontroller-based physical controller which communicates via OSC with nymphes-osc

# What platforms are supported?
- macOS
- Windows
- Linux (Experimental)
   - Including Raspberry Pi OS

# Projects Which Use nymphes-osc:
- [Blue and Pink Synth Editor](https://github.com/jtpack/Blue-and-Pink-Synth-Editor)

# How to Get Started:

## 1. Clone this repository to your home directory
   - `$ cd ~`
   - `$ git clone https://github.com/jtpack/nymphes-osc.git`

## 2. Create a virtual environment and activate it
- `$ cd nymphes-osc`
- macOS and Linux: 
  - `$ python3 -m venv venv`
  - `$ source venv/bin/activate`
- Windows: 
  - `$ py -3 -m venv venv`
  - `$ venv\Scripts\activate`
  - _If you are using Windows PowerShell and get an error message, you may need to first use the following command:_ 
    - `$ Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`

## 3. Install the nymphes-osc package into the virtual environment
`pip install -e .`

### Windows: Manual Installation of python-rtmidi
Make sure you have Cmake installed
- Download python-rtmidi source code
  - `$ cd ~/nymphes-osc`
  - `$ git clone --recurse-submodules https://github.com/SpotlightKid/python-rtmidi.git`
- Increase the RtMidiInData bufferSize in RtMidi.h
  - `$ cd ~/nymphes-osc/python-rtmidi/src/rtmidi`
  - Open RtMidi.h and find the RtMidiInData Default constructor
    - Change `bufferSize(1024)` to `bufferSize(8196)`
    - Save the file
  - Commit the changes to the local python-midi and rtmidi repositories
    - This appears to be necessary for the changes to work
    - `$ cd ~/nymphes-osc/python-rtmidi/src/rtmidi`
    - `$ git add RtMidi.h`
    - `$ git commit -m "Increased bufferSize to 8196 in RtMidiInData default constructor"`
    - `$ cd ~/nymphes-osc/python-rtmidi`
    - `$ git add -A`
    - `$ git commit -m "Increased bufferSize to 8196 in RtMidiInData default constructor"`
- Install packages needed to build a wheel and install it
  - `$ pip install build installer`
- Build the wheel
  - `$ cd ~/nymphes-osc/python-rtmidi`
  - `$ python -m build`
- Install the newly-built wheel into the virtual environment
  - `$ python -m installer <Full absolute path to the .whl file that was just built>`
    - example: `$ python -m installer C:\Users\scott\nymphes-osc\python-rtmidi\dist\python_rtmidi-1.5.8-cp312-cp312-win_amd64.whl`

## 4. Run nymphes-osc
- `$ cd ~/nymphes-osc`
- `$ python -m nymphes_osc`

## 5. Build an executable
- `pyinstaller nymphes-osc.spec`
  - The executable file will be in the dist folder:
    - ie: nymphes-osc/dist/nymphes-osc (nymphes-osc.exe on Windows)

# Using nymphes-osc:
- Run it on the command line and send it OSC messages
  - Register as an OSC client to receive OSC messages from nymphes-osc
- Write a program which runs nymphes-osc in the background

# Command Line Arguments
`--server_host "SERVER_HOST"`
  - The hostname or IP address to use when listening for incoming OSC messages.
  - Type: String. Use quotes around the host name or IP address.
  - Optional. If not supplied, then the local IP address is detected and used

`--server_port SERVER_PORT`
  - The port to use when listening for incoming OSC messages.
  - Type: Int
  - Optional. If not supplied, use 1237.
  
`--client_host "CLIENT_HOST"`
  - The hostname or IP address to use for the OSC client.
  - Type: String. Use quotes around the host name or IP address.
  - Optional. If not supplied, then the server will wait for clients to register themselves.

`--client_port CLIENT_PORT`
  - The port to use for the OSC client. 
  - Type: Int
  - Optional. If not supplied, then the server will wait for clients to register themselves.

`--midi_channel MIDI_CHANNEL`
  - The MIDI Channel that Nymphes is set to use. 1 to 16.
  - Type: Int
  - Optional. If not supplied, then 1 is used.

`--use_mdns`
  - If supplied, then use mDNS to advertise on the network
  - Type: Flag.
  - Optional. If not supplied, then mDNS will not be used.

`--custom_mdns_name "MDNS_NAME"`
  - If supplied, and if --use_mdns is also supplied, then use mDNS to advertise on the network with this name
  - Type: String. Use quotes around the name.
  - Optional. If not supplied, then 

`--osc_log_level LOG_LEVEL`
  - Sets the log level for nymphes_osc
  - Type: String. Possible values: critical, warning, debug, error, info
  - Optional. If not supplied, then info is used.

`--midi_log_level LOG_LEVEL`
  - Sets the log level for nymphes_midi
  - Type: String. Possible values: critical, warning, debug, error, info
  - Optional. If not supplied, then info is used.

`--presets_directory_path "PATH"`
  - The path to use for preset files
  - Type: String. Use quotes around the path.
  - Optional. If not supplied, then use the default:
    - On macOS, this is ~/Library/Application Support/nymphes-osc/presets
    - On all other platforms this is ~/nymphes-osc data/presets

`--disable_midi_ports`
  - Prevents scanning for and using MIDI input and output ports for connecting MIDI controllers
  - Type: Flag.
  - Optional. If not supplied, then MIDI input and output ports will be enabled.

`--exit_when_stdin_closes`
  - Exits when standard input is closed. A program that starts nymphes-osc can use this, with a pipe as standard input, so that nymphes-osc does not keep running if that program exits or crashes.
  - Type: Flag.
  - Optional. If not supplied, then standard input is ignored.


You can also use `nymphes-osc --help` to see a help message listing the arguments

# Log Files
- Each server writes its own log file, named after its port: ie: `log-1237.txt`. Servers running at the same time on different ports have separate logs.
- When a server starts, the log from the last time its port was used is kept as `log-1237-previous.txt`.
- The files are in the `logs` folder of the nymphes-osc data folder:
  - On macOS, this is ~/Library/Application Support/nymphes-osc/logs
  - On all other platforms this is ~/nymphes-osc data/logs

# Features


# OSC Commands Received by nymphes-osc

## OSC Client Registration

Register as an OSC client to receive responses from the nymphes-osc server.
The server will accept messages from sources that have not registered as a client, 
but cannot reply to them as it doesn't know which port they are listening on.

If a registered client becomes unreachable, it is automatically unregistered.

When a client registers while a Nymphes is connected, the server tells it which preset is loaded by sending the message it would have received when that preset was loaded: `/loaded_preset`, `/loaded_file` or `/loaded_init_file` (saving to a slot or file counts as loading it). No preset message is sent if no preset has been loaded since nymphes-osc started, if a client has sent `/clear_current_preset`, or if settings have since arrived as a preset dump from a MIDI input port. If there are unsaved changes, `/unsaved_changes` follows. Before these, the client gets `/received_preset_dump_from_nymphes` for each preset slot Nymphes has sent a dump for, so it can tell which slots are empty (Nymphes sends no dump for an empty slot), followed by `/preset_matches_file` for each slot that matches a preset file and `/preset_matches_factory_preset` for each slot that matches a factory preset, and `/preset_fingerprint` for each slot.

nymphes-osc does not load a preset by itself, and it can't ask Nymphes for its current parameters. So until a preset is loaded or clients have set every parameter, it doesn't know what they are. If so, a client gets `/parameters_unknown` when it registers, rather than the parameters. It can then request what it wants, such as by loading a preset or by sending all of its own parameters. Once the parameters are known, clients get all of them when they register while a Nymphes is connected, and Nymphes is sent them again if it is disconnected and reconnected.

#### /register_client
- Description: Register an OSC client specifying the port. The sender's IP address will be detected and used as the client's IP address.
- Arguments:
  - 0
    - Type: Int
    - Description: Port that host will be listening on

#### /register_client_with_ip_address
- Description: Register an OSC client, specifying the IP address and port.
- Arguments:
  - 0
    - Type: String
    - Description: Host name or IP address (ie: 192.168.0.52)
  - 1
    - Type: Int
    - Description: Port that host will be listening on

#### /unregister_client
- Description: Unregister a client, specifying the port. The sender's IP address will be detected and used as the client's IP address.
- Arguments:
  - 0
    - Type: Int
    - Description: Client port
  
#### /unregister_client_with_ip_address
- Description: Unregister a client, specifying the IP address and port.
- Arguments:
  - 0
    - Type: String
    - Description: Host name or IP address of client
  - 1
    - Type: Int
    - Description: Client port


## Preset Handling

### Loading Presets

#### /load_preset
- Description: Load a preset from one of Nymphes' memory slots
- Arguments:
  - 0
    - Type: String
    - Description: Preset Type
    - Possible Values: 'user' or 'factory'
  - 1
    - Type: String
    - Description: Preset Bank 
    - Possible Values: 'A' through 'G'
  - 2
    - Type: Int
    - Description: Preset Number 
    - Possible Values: 1 through 7

#### /load_file
- Description: Load a .txt preset file or .syx sysex file from disk and send to Nymphes via SYSEX using a non-persistent import
- Arguments:
  - 0
    - Type: String
    - Description: Filepath to load

#### /load_init_file
- Description: Load the init preset file (init.txt). It is only loaded when a client requests it.
- Arguments: None

#### /clear_current_preset
- Description: Forget which preset is loaded. Send this before replacing all parameters with a client's own (ie: when opening a project), so that clients are no longer told that the last preset is loaded. The parameters are not changed. The next parameter change results in `/unsaved_changes`.
- Arguments: None

#### /clear_unsaved_changes
- Description: Treat the current settings as having no unsaved changes. Send this after setting parameters that should not count as changes (ie: after sending all of a project's parameters). Nothing is saved, and the parameters are not changed. All clients are sent `/unsaved_changes_cleared`, or `/parameters_unknown` if some parameters are not known, so that the client can send them again. The next parameter change results in `/unsaved_changes`.
- Arguments: None

### Saving to Preset Slots

#### /save_to_preset
- Description: Save the current settings to one of Nymphes' preset slots
- Arguments:
  - 0
    - Type: String
    - Description: Preset Type
    - Possible Values: 'user' or 'factory'
  - 1
    - Type: String
    - Description: Preset Bank 
    - Possible Values: 'A' through 'G'
  - 2
    - Type: Int
    - Description: Preset Number 
    - Possible Values: 1 through 7

#### /load_file_to_preset
- Description: Load a preset file from disk and send via SYSEX to Nymphes, writing to a preset slot
- Arguments:
  - 0
    - Type: String
    - Description: Filepath of preset to load
  - 1
    - Type: String
    - Description: Preset Type
    - Possible Values: 'user' or 'factory'
  - 2
    - Type: String
    - Description: Preset Bank 
    - Possible Values: 'A' through 'G'
  - 3
    - Type: Int
    - Description: Preset Number 
    - Possible Values: 1 through 7

### Saving to Preset Files

#### /save_to_file
- Description: Save to a preset file on disk
- Arguments:
  - 0
    - Type: String
    - Description: Destination filepath

#### /save_preset_to_file
- Description: Write the contents of a preset slot to a file on disk
- Arguments:
  - 0
    - Type: String
    - Description: Destination filepath
  - 1
    - Type: String
    - Description: Preset Type
    - Possible Values: 'user' or 'factory'
  - 2
    - Type: String
    - Description: Preset Bank 
    - Possible Values: 'A' through 'G'
  - 3
    - Type: Int
    - Description: Preset Number 
    - Possible Values: 1 through 7

### Other

#### /request_preset_dump
- Description: Send a dump request to Nymphes via SYSEX. This causes Nymphes to send all of its presets via SYSEX messages
- Arguments: None

## MIDI Port Control

#### /connect_nymphes
- Description: Connect to Nymphes using the specified MIDI Input and Output Ports
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI Input port for Nymphes (as reported by mido.get_input_names())
  - 1
    - Type: String
    - Description: The name of the MIDI Output port for Nymphes (as reported by mido.get_output_names())

#### /connect_first_detected_nymphes
- Description: Connect to the first Nymphes connected to the computer

#### /disconnect_nymphes
- Description: Disconnect from Nymphes MIDI ports
- Arguments: None

#### /connect_midi_input
- Description: Connect the specified MIDI Input Port. Messages received from connected MIDI Input Ports are will be interpreted by nymphes-midi and passed on to Nymphes.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the port (as reported by mido.get_input_names())

#### /disconnect_midi_input
- Description: Disconnect the specified MIDI Input Port. Messages will no longer be received from the port.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the port (as reported by mido.get_input_names())

#### /enable_midi_feedback_suppression
- Description: Enable MIDI feedback suppression, ignoring any received copies of MIDI messages recently sent to MIDI output ports
- Arguments: None

#### /disable_midi_feedback_suppression
- Description: Disable MIDI feedback suppression
- Arguments: None

#### /connect_midi_output
- Description: Connect the specified MIDI Output Port. Messages from Nymphes and software clients will be passed on to connected MIDI Output Ports.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the port (as reported by mido.get_output_names())

#### /disconnect_midi_output
- Description: Disconnect the specified MIDI Output Port. Messages will no longer be sent to the port.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the port (as reported by mido.get_output_names())

## Setting Nymphes Parameters

### Oscillator Settings

#### Wave Shape
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /osc/wave/value
  - /osc/wave/mod_wheel
  - /osc/wave/velocity
  - /osc/wave/aftertouch
  - /osc/wave/lfo2

#### Pulsewidth
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /osc/pulsewidth/value  
  - /osc/pulsewidth/mod_wheel
  - /osc/pulsewidth/velocity
  - /osc/pulsewidth/aftertouch
  - /osc/pulsewidth/lfo2

#### Voice Mode
- Address: /osc/voice_mode/value
- Value Type: Int
    - 0: Polyphonic
      - 6 note polyphony
      - 1 voice per note
    - 1: Unison Mode A
      - 1 note polyphony
      - 6 voices in unison
    - 2: Unison Mode B
      - 1 note polyphony
      - 4 voices in unison
    - 3: Tri
      - 3 note polyphony
      - 2 voices per note
    - 4: Duo
      - 2 note polyphony
      - 3 voices per note
    - 5: Monophonic
      - 1 note polyphony
      - 1 voice per note

#### Legato
- Address: /osc/legato/value
- Value Type: Int
  - 0: Off
  - 127: On

### Pitch Settings

#### Detune
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /pitch/detune/value   
  - /pitch/detune/mod_wheel
  - /pitch/detune/velocity
  - /pitch/detune/aftertouch
  - /pitch/detune/lfo2

#### Chord Selector
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /pitch/chord/value
  - /pitch/chord/mod_wheel
  - /pitch/chord/velocity
  - /pitch/chord/aftertouch
  - /pitch/chord/lfo2

#### Pitch EG Depth
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /pitch/eg/value
  - /pitch/eg/mod_wheel
  - /pitch/eg/velocity
  - /pitch/eg/aftertouch
  - /pitch/eg/lfo2

#### Pitch LFO1 Depth
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /pitch/lfo1/value
  - /pitch/lfo1/mod_wheel
  - /pitch/lfo1/velocity
  - /pitch/lfo1/aftertouch
  - /pitch/lfo1/lfo2

#### Glide
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /pitch/glide/value   
  - /pitch/glide/mod_wheel
  - /pitch/glide/velocity
  - /pitch/glide/aftertouch
  - /pitch/glide/lfo2

### Amp EG Settings

#### Attack
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /amp_eg/attack/value   
  - /amp_eg/attack/mod_wheel
  - /amp_eg/attack/velocity
  - /amp_eg/attack/aftertouch
  - /amp_eg/attack/lfo2

#### Decay
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /amp_eg/decay/value   
  - /amp_eg/decay/mod_wheel
  - /amp_eg/decay/velocity
  - /amp_eg/decay/aftertouch
  - /amp_eg/decay/lfo2

#### Sustain
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /amp_eg/sustain/value   
  - /amp_eg/sustain/mod_wheel
  - /amp_eg/sustain/velocity
  - /amp_eg/sustain/aftertouch
  - /amp_eg/sustain/lfo2

#### Release
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /amp_eg/release/value   
  - /amp_eg/release/mod_wheel
  - /amp_eg/release/velocity
  - /amp_eg/release/aftertouch
  - /amp_eg/release/lfo2

### Mix Settings

#### Oscillator Level
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /mix/osc/value   
  - /mix/osc/mod_wheel
  - /mix/osc/velocity
  - /mix/osc/aftertouch
  - /mix/osc/lfo2

#### Sub Level
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /mix/sub/value   
  - /mix/sub/mod_wheel
  - /mix/sub/velocity
  - /mix/sub/aftertouch
  - /mix/sub/lfo2

#### Noise Level
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /mix/noise/value   
  - /mix/noise/mod_wheel
  - /mix/noise/velocity
  - /mix/noise/aftertouch
  - /mix/noise/lfo2

#### Main Level
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Address: /mix/level/value

### LPF Settings

#### Cutoff
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lpf/cutoff/value   
  - /lpf/cutoff/mod_wheel
  - /lpf/cutoff/velocity
  - /lpf/cutoff/aftertouch
  - /lpf/cutoff/lfo2

#### Resonance
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lpf/resonance/value   
  - /lpf/resonance/mod_wheel
  - /lpf/resonance/velocity
  - /lpf/resonance/aftertouch
  - /lpf/resonance/lfo2

#### Tracking
- - Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lpf/tracking/value   
  - /lpf/tracking/mod_wheel
  - /lpf/tracking/velocity
  - /lpf/tracking/aftertouch
  - /lpf/tracking/lfo2

#### Envelope Depth
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lpf/eg/value   
  - /lpf/eg/mod_wheel
  - /lpf/eg/velocity
  - /lpf/eg/aftertouch
  - /lpf/eg/lfo2

#### LFO1 Depth
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lpf/lfo1/value   
  - /lpf/lfo1/mod_wheel
  - /lpf/lfo1/velocity
  - /lpf/lfo1/aftertouch
  - /lpf/lfo1/lfo2

### HPF Settings

#### Cutoff
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /hpf/cutoff/value   
  - /hpf/cutoff/mod_wheel
  - /hpf/cutoff/velocity
  - /hpf/cutoff/aftertouch
  - /hpf/cutoff/lfo2

### Filter Envelope Settings

#### Attack
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /filter_eg/attack/value   
  - /filter_eg/attack/mod_wheel
  - /filter_eg/attack/velocity
  - /filter_eg/attack/aftertouch
  - /filter_eg/attack/lfo2

#### Decay
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /filter_eg/decay/value   
  - /filter_eg/decay/mod_wheel
  - /filter_eg/decay/velocity
  - /filter_eg/decay/aftertouch
  - /filter_eg/decay/lfo2

#### Sustain
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /filter_eg/sustain/value   
  - /filter_eg/sustain/mod_wheel
  - /filter_eg/sustain/velocity
  - /filter_eg/sustain/aftertouch
  - /filter_eg/sustain/lfo2

#### Release
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /filter_eg/release/value   
  - /filter_eg/release/mod_wheel
  - /filter_eg/release/velocity
  - /filter_eg/release/aftertouch
  - /filter_eg/release/lfo2

### LFO1 (Pitch-Filter LFO) Settings

#### Rate
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo1/rate/value   
  - /lfo1/rate/mod_wheel
  - /lfo1/rate/velocity
  - /lfo1/rate/aftertouch
  - /lfo1/rate/lfo2

#### Wave
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo1/wave/value   
  - /lfo1/wave/mod_wheel
  - /lfo1/wave/velocity
  - /lfo1/wave/aftertouch
  - /lfo1/wave/lfo2

#### Delay
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo1/delay/value   
  - /lfo1/delay/mod_wheel
  - /lfo1/delay/velocity
  - /lfo1/delay/aftertouch
  - /lfo1/delay/lfo2

#### Fade
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo1/fade/value   
  - /lfo1/fade/mod_wheel
  - /lfo1/fade/velocity
  - /lfo1/fade/aftertouch
  - /lfo1/fade/lfo2

#### Type
- Address: /lfo1/type/value
- Value Type: Int
  - 0: BPM
  - 1: Low
  - 2: High
  - 3: Track

#### Key Sync
- Address: /lfo1/key_sync/value
- Value Type: int
  - 0: Off
  - 1: On

### LFO2 Settings

#### Rate
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo2/rate/value   
  - /lfo2/rate/mod_wheel
  - /lfo2/rate/velocity
  - /lfo2/rate/aftertouch
  - /lfo2/rate/lfo2

#### Wave
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo2/wave/value   
  - /lfo2/wave/mod_wheel
  - /lfo2/wave/velocity
  - /lfo2/wave/aftertouch
  - /lfo2/wave/lfo2

#### Delay
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo2/delay/value   
  - /lfo2/delay/mod_wheel
  - /lfo2/delay/velocity
  - /lfo2/delay/aftertouch
  - /lfo2/delay/lfo2

#### Fade
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /lfo2/fade/value   
  - /lfo2/fade/mod_wheel
  - /lfo2/fade/velocity
  - /lfo2/fade/aftertouch
  - /lfo2/fade/lfo2

#### Type
- Address: /lfo2/type/value
- Value Type: Int
  - 0: BPM
  - 1: Low
  - 2: High
  - 3: Track

#### Key Sync
- Address: /lfo2/key_sync/value
- Value Type: int
  - 0: Off
  - 1: On

### Reverb Settings

#### Size
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /reverb/size/value   
  - /reverb/size/mod_wheel
  - /reverb/size/velocity
  - /reverb/size/aftertouch
  - /reverb/size/lfo2

#### Decay
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /reverb/decay/value   
  - /reverb/decay/mod_wheel
  - /reverb/decay/velocity
  - /reverb/decay/aftertouch
  - /reverb/decay/lfo2

#### Filter
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /reverb/filter/value   
  - /reverb/filter/mod_wheel
  - /reverb/filter/velocity
  - /reverb/filter/aftertouch
  - /reverb/filter/lfo2

### Mix Settings
- Value Type: 
  - Float (0.0 to 127.0) 
  - Int (0 to 127)
- Addresses:
  - /reverb/mix/value   
  - /reverb/mix/mod_wheel
  - /reverb/mix/velocity
  - /reverb/mix/aftertouch
  - /reverb/mix/lfo2

### Chord 0 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_0/root/value
  - /chord_0/semi_1/value
  - /chord_0/semi_2/value
  - /chord_0/semi_3/value
  - /chord_0/semi_4/value
  - /chord_0/semi_5/value

### Chord 1 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_1/root/value
  - /chord_1/semi_1/value
  - /chord_1/semi_2/value
  - /chord_1/semi_3/value
  - /chord_1/semi_4/value
  - /chord_1/semi_5/value

### Chord 2 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_2/root/value
  - /chord_2/semi_1/value
  - /chord_2/semi_2/value
  - /chord_2/semi_3/value
  - /chord_2/semi_4/value
  - /chord_2/semi_5/value

### Chord 3 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_3/root/value
  - /chord_3/semi_1/value
  - /chord_3/semi_2/value
  - /chord_3/semi_3/value
  - /chord_3/semi_4/value
  - /chord_3/semi_5/value

### Chord 4 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_4/root/value
  - /chord_4/semi_1/value
  - /chord_4/semi_2/value
  - /chord_4/semi_3/value
  - /chord_4/semi_4/value
  - /chord_4/semi_5/value

### Chord 5 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_5/root/value
  - /chord_5/semi_1/value
  - /chord_5/semi_2/value
  - /chord_5/semi_3/value
  - /chord_5/semi_4/value
  - /chord_5/semi_5/value

### Chord 6 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_6/root/value
  - /chord_6/semi_1/value
  - /chord_6/semi_2/value
  - /chord_6/semi_3/value
  - /chord_6/semi_4/value
  - /chord_6/semi_5/value

### Chord 7 Settings
- Value Type:
  - Int
- Value Range:
  - Root values are 0 to 127
  - Semitone values are -127 to 127
- Addresses:
  - /chord_7/root/value
  - /chord_7/semi_1/value
  - /chord_7/semi_2/value
  - /chord_7/semi_3/value
  - /chord_7/semi_4/value
  - /chord_7/semi_5/value


## Performance Controls

#### /mod_wheel
- Description: Send a mod wheel MIDI Control Change message (CC 1) to Nymphes and connected MIDI Output Ports
- Arguments:
  - 0
    - Type: Int
    - Range: 0 to 127

#### /aftertouch
- Description: Send a channel aftertouch MIDI message to Nymphes and connected MIDI Output Ports
- Arguments:
  - 0
    - Type: Int
    - Range: 0 to 127

#### /sustain_pedal
- Description: Sustain Pedal status
- Arguments:
  - 0
    - Type: Int
    - Values:
      - 0: Off
      - 1: On

## MIDI Messages Over OSC

These generate MIDI messages, allowing clients to send MIDI to Nymphes across the network rather than requiring
a pair of actual MIDI interfaces. These MIDI messages are handled as if they came from a connected MIDI input port.
The OSC messages themselves are not relayed to other connected OSC clients.

#### /midi/note_on
- Description: A MIDI Note-On Message
  - Arguments:
    - 0
      - Description: Note Number
      - Type: Int
      - Range: 0 to 127
    - 1
      - Description: Velocity
      - Type: Int
      - Range: 0 to 127
    - 2
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/note_off
- Description: A MIDI Note-Off Message
  - Arguments:
    - 0
      - Description: Note Number
      - Type: Int
      - Range: 0 to 127
    - 1
      - Description: Velocity
      - Type: Int
      - Range: 0 to 127
    - 2
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/cc
- Description: A MIDI Control Change Message
  - Arguments:
    - 0
      - Description: Controller Number
      - Type: Int
      - Range: 0 to 127
    - 1
      - Description: Value
      - Type: Int
      - Range: 0 to 127
    - 2
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/pitchbend
- Description: A MIDI Pitch Bend Message
  - Arguments:
    - 0
      - Description: Amount
      - Type: Int
      - Range: -8192 to 9191
    - 1
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/aftertouch
- Description: A MIDI Aftertouch Message
  - Arguments:
    - 0
      - Description: Amount
      - Type: Int
      - Range: 0 to 127
    - 1
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/poly_aftertouch
- Description: A MIDI Poly Aftertough Message
  - Arguments:
    - 0
      - Description: Note Number
      - Type: Int
      - Range: 0 to 127
    - 1
      - Description: Amount
      - Type: Int
      - Range: 0 to 127
    - 2
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/program_change
- Description: A MIDI Program Change Message
  - Arguments:
    - 0
      - Description: Program Number
      - Type: Int
      - Range: 0 to 127
    - 1
      - Description: Channel
      - Type: Int
      - Range: 1 to 16

#### /midi/clock
- Description: A MIDI Clock Message
  - Arguments: None

#### /midi/start
- Description: A MIDI Start Message
  - Arguments: None

#### /midi/stop
- Description: A MIDI Stop Message
  - Arguments: None

#### /midi/continue
- Description: A MIDI Continue Message
  - Arguments: None

- #### /midi/song_position
- Description: A MIDI Song Position Message
  - Arguments:
    - 0
      - Description: Song Position
      - Type: Int
      - Range: 0 to 16383

## Other Settings and Controls

#### /set_nymphes_midi_channel
- Description: Inform nymphes-osc of the MIDI channel that Nymphes is using
- Arguments:
  - 0
    - Type: Int
    - Range: 1 to 16
    - Description: The MIDI channel

# OSC Messages Sent to Clients

## OSC Client Events

#### /client_registered
- Description: An OSC client has just been registered
- Arguments:
  - 0
    - Type: String
    - Description: Host name or IP address of client
  - 1
    - Type: Int
    - Description: Port that host is listening on

#### /client_unregistered
- Description: An OSC client has just been unregistered
- Arguments:
  - 0
    - Type: String
    - Description: Host name or IP address of client
    - 1
      - Type: Int
      - Description: Port of client 

#### /heartbeat
- Description: This message is sent to all registered clients at regular intervals so they know that the server is still online
- Arguments: None

## Preset Events

### Loading Presets

#### /loaded_preset
- Description: A preset has just been loaded on Nymphes
- Arguments:
  - 0
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 1
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 2
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

#### /loaded_file
- Description: A preset file has just been loaded
- Arguments:
  - 0
    - Type: String
    - Description: Filepath of loaded file

#### /loaded_init_file
- Description: The init preset file (init.txt) has just been loaded
- Arguments:
  - 0
    - Type: String
    - Description: Filepath of the file
    
### Saving to Preset Slots

#### /saved_to_preset
- Description: The current settings have been written into a preset slot.
- Arguments:
  - 0
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 1
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 2
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

#### /loaded_file_to_preset
- Description: A file has just been loaded and written into a Nymphes preset slot.
- Arguments:
  - 0
    - Type: String
    - Description: Filepath of loaded preset
  - 1
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 2
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 3
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

### Saving to Preset Files

#### /saved_to_file
- Description: The current settings have been saved to a preset file
- Arguments:
  - 0
    - Type: String
    - Description: Filepath of saved preset

#### /saved_preset_to_file
- Description: The contents of a preset slot have been saved to a file
- Arguments:
  - 0
    - Type: String
    - Description: Filepath of loaded preset
  - 1
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 2
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 3
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

### Other

#### /requested_preset_dump
- Description: A full preset dump has been requested from Nymphes
- Arguments: None

#### /received_preset_dump_from_nymphes
- Description: Received a preset from Nymphes as a persistent import, so this is a preset dump
- Arguments:
  - 0
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 1
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 2
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

#### /preset_matches_file
- Description: Which preset file in the presets directory a preset slot matches, meaning all of its parameters are equal (floats compared to one decimal place). Sent when a slot's match changes: when its preset dump is received, when it is saved to or loaded from a file, and when a preset file is saved. When several files match, the alphabetically first file name is used. Slots are matched again after `/requested_preset_dump`, and clients should then forget earlier matches.
- Arguments:
  - 0
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 1
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 2
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7
  - 3
    - Type: String
    - Description: Path of the matching preset file, or an empty string if the slot no longer matches a file

#### /preset_matches_factory_preset
- Description: Which of the Nymphes factory presets a preset slot (user or factory) matches, meaning all of its parameters are equal (floats compared to one decimal place), named as in the Nymphes user manual. Matches use reference copies of the original factory presets kept in `nymphes_midi/FactoryPresets.py`, so a factory slot that has been overwritten is not named after the original. Sent at the same times as `/preset_matches_file`. When several factory presets are equal, the first in bank order is used. To capture the reference copies again, connect a Nymphes whose factory slots hold the original presets, close anything else using its MIDI ports, and run `python -m nymphes_midi.capture_factory_presets`, which rewrites `FactoryPresets.py`.
- Arguments:
  - 0
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 1
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 2
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7
  - 3
    - Type: String
    - Description: Name of the matching factory preset, such as 'LONG PAD 1', or an empty string if the slot no longer matches a factory preset

#### /preset_fingerprint
- Description: A fingerprint of the settings in a preset slot. Slots have the same fingerprint when all of their parameters are equal (floats compared to one decimal place). It does not change when nymphes-osc is restarted, so a client can store it and check later whether a slot has been changed. Sent when a slot's preset dump is received, when a preset is saved to or loaded from the slot, but only if the fingerprint has changed since it was last sent. A client gets all of them when it registers. Empty slots have none. All fingerprints are sent again after `/requested_preset_dump`, and clients should then forget earlier ones.
- Arguments:
  - 0
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 1
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 2
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7
  - 3
    - Type: String
    - Description: The fingerprint: 16 hexadecimal digits

#### /loaded_preset_dump_from_midi_input_port
- Description: A preset has been received via SYSEX from a MIDI Input Port.
- Arguments:
  - 0
    - Type: String
    - Description: Name of the MIDI input port
  - 1
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 2
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 3
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

#### /saved_preset_dump_from_midi_input_port_to_preset
- Description: Received a persistent preset from a MIDI Input port and passed it on to Nymphes, writing it to a memory slot
- Arguments:
  - 0
    - Type: String
    - Description: Name of the MIDI input port
  - 1
    - Type: String
    - Description: Type of preset
      - 'user' or 'factory'
  - 2
    - Type: String
    - Description: Bank
      - Possible Values: 'A', 'B', 'C', 'D', 'E', 'F', 'G'
  - 3
    - Type: Int
    - Description: Preset Number
      - Possible Values: 1, 2, 3, 4, 5, 6, 7

#### /unsaved_changes
- Description: There are unsaved changes since the current preset was loaded or saved. Sent once, on the first change after a load or save, and also to a newly registered client if there are unsaved changes at that time.
- Arguments: None

#### /unsaved_changes_cleared
- Description: A client has sent `/clear_unsaved_changes`, so the current settings no longer count as having unsaved changes. This is not sent when a preset is loaded or saved, which also clears them.
- Arguments: None

#### /parameters_unknown
- Description: nymphes-osc doesn't know Nymphes' current parameters, because no preset has been loaded and clients have not set every parameter. Sent to a client when it registers, and to all clients when Nymphes connects. The parameters are not sent. They become known when a preset is loaded (by a client or on Nymphes itself), or when clients have set every parameter. Until then, parameters can be set individually, but fractional values are rounded, chord settings are not sent to Nymphes, and `/save_to_preset` and `/save_to_file` result in an `/error`.
- Arguments: None

## MIDI Port Events

### Nymphes Connection

#### /nymphes_midi_input_detected
- Description: A new Nymphes MIDI input port has been detected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the newly-detected MIDI input port

#### /nymphes_midi_input_no_longer_detected
- Description: A previously-detected Nymphes MIDI input port is no longer detected.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the Nymphes MIDI input port that is no longer detected

#### /nymphes_midi_output_detected
- Description: A new Nymphes MIDI output port has been detected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the newly-detected Nymphes MIDI output port

#### /nymphes_midi_output_no_longer_detected
- Description: A previously-detected Nymphes MIDI output port is no longer detected.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the Nymphes MIDI output port that is no longer detected 

#### /nymphes_connected
- Description: The Nymphes synthesizer has just been connected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI input port for messages from Nymphes
  - 1
    - Type: String
    - Description: The name of the MIDI output port for messages to Nymphes

#### /nymphes_disconnected
- Description: The Nymphes synthesizer has just been disconnected
- Arguments: None

### MIDI Input Ports 

#### /midi_input_detected
- Description: A new MIDI input port has been detected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the newly-detected MIDI input port

#### /midi_input_no_longer_detected
- Description: A previously-detected MIDI input port is no longer detected.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI input port that is no longer detected 

#### /midi_input_connected
- Description: A MIDI input port has been connected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI input port

#### /midi_input_disconnected
- Description: A MIDI input port has been disconnected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI input port

#### /midi_feedback_suppression_enabled
- Description: MIDI feedback suppression has been enabled, ignoring received copies of MIDI messages that were recently sent to MIDI output ports
- Arguments: None

#### /midi_feedback_suppression_disabled
- Description: MIDI feedback suppression has been disabled.
- Arguments: None

#### /midi_feedback_detected
- Description: MIDI feedback has been detected. Ie: A copy of a recently-sent MIDI messages has been received.
- Arguments: None

### MIDI Output Ports

#### /midi_output_detected
- Description: A new MIDI output port has been detected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the newly-detected MIDI output port

#### /midi_output_no_longer_detected
- Description: A previously-detected MIDI output port is no longer detected.
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI output port that is no longer detected

#### /midi_output_connected
- Description: A MIDI output port has been connected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI output port

#### /midi_output_disconnected
- Description: A MIDI output port has been disconnected
- Arguments:
  - 0
    - Type: String
    - Description: The name of the MIDI output port

## Performance Controls

#### /mod_wheel
- Description: A mod wheel MIDI Control Change Message (CC 1) has been received from a MIDI Input Port
- Arguments:
  - 0
    - Type: Int
    - Range: 0 to 127

#### /aftertouch
- Description: A channel aftertouch MIDI message has been received from a MIDI Input Port
- Arguments:
  - 0
    - Description: Aftertouch Amount
    - Type: Int
    - Range: 0 to 127

#### /poly_aftertouch
- Description: A poly aftertouch MIDI message has been received from a MIDI Input Port
- Arguments:
  - 0
    - Description: MIDI Channel
    - Type: Int
    - Range: 1 to 16
  - 1
    - Description: Aftertouch Amount
    - Type: Int
    - Range: 0 to 127

#### /velocity
- Description: The velocity value of the most recently-received MIDI note-on message. nymphes_osc will output this message whenever a new note_on message is received. We only send this OSC message. We do not respond to incoming messages of this type.
- Arguments:
  - 0
    - Type: Int
    - Range: 0 to 127

#### /sustain_pedal
- Description: Sustain Pedal status
- Arguments:
  - 0
    - Type: Int
    - Values:
      - 0: Off
      - 1: On

## Other Messages

#### /status
- Description: A general status message. These messages mirror those output on the console of the machine running the nymphes_osc application
- Arguments:
  - 0
    - Type: String

#### /error
- Description: An error message. These messages mirror those output on the console of the machine running the nymphes_osc application
- Arguments:
  - 0
    - Type: String
    - Description: Error Message
  - 1
    - Type: String
    - Description: Error Message Extra Detail

#### /nymphes_midi_channel_changed
- Description: The MIDI channel that Nymphes uses changed
- Arguments:
  - 0
    - Type: Int
    - Range: 1 to 16
    - Description: The MIDI channel

#### /presets_directory_path
- Description: The absolute path to the presets directory. Sent to clients upon registering.
- Arguments:
  - 0
    - Type: String
 
#### /mod_source
- Description: Nymphes' current modulation source has changed (NymphesMIDI received MIDI CC #30 from Nymphes)
- Arguments:
  - 0
    - Type: Int
    - Values: 0 to 3
