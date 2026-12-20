# Watchtower Lite - Development Journal

## Project Information

- Developer: Makayla Reese
- Version: 1.0
- Development dates: December 19-20, 2026
- Language: Python
- Environment: Windows, Visual Studio Code

## Project Objective

Develop a functional network availability monitoring
tool while strengthening practical programming,
networking, debugging, and version control skills.

## Development Timeline

### December 19, 2026

- Defined project requirements and scope.
- Attempted Ubuntu Server installation in VirtualBox.
- Encountered recurring virtual machine crashes.
- Deferred virtualization troubleshooting to prevent
  delays in project development.
- Transitioned to native Windows development.
- Verified Python and Git installations.
- Established the project directory.
- Successfully tested localhost connectivity.

### December 20, 2026

- Executed Windows ping commands through Python.
- Implemented conditional status detection.
- Captured and suppressed raw command output.
- Created a reusable device checking function.
- Improved IPv4 ping response detection.
- Implemented device dictionaries and iteration.
- Added dynamic IP address input.
- Tested physical device connectivity using an iPhone.
- Verified online and offline detection.
- Implemented timestamps and persistent logging.
- Initialized a local Git repository.
- Configured Git file exclusions.
- Implemented IPv4 address validation.
- Added command timeout and exception handling.
- Conducted deliberate file-writing failure testing.
- Corrected exception-handling issues.
- Removed redundant input validation.
- Added terminal header and footer.
- Prepared project documentation.

## Troubleshooting and Lessons Learned

| Problem | Solution | Lesson |
|---------|----------|--------|
| VirtualBox crashes | Switched to native Windows development | Avoid unnecessary project dependencies |
| Unnecessary Python import | Removed unused unittest import | Review imported modules |
| Incorrect indentation | Moved conditional logic inside the function | Understand Python scope and indentation |
| Misleading ping exit codes | Checked for IPv4 echo reply evidence | Command exit codes have limitations |
| Git repository missing | Initialized repository with git init | Understand local version control |
| Empty log file | Saved and reran logging implementation | Verify persistent storage |
| Log exclusion issue | Reviewed gitignore and Git status | Protect private operational data |
| Invalid IP input | Implemented IPv4 validation | Validate user input |
| Uncaught file-writing exception | Corrected exception handling | Handle failures without crashing |
| Redundant validation | Consolidated validation into the function | Refactor repeated logic |

## Testing Results

| Test | Result |
|------|--------|
| Manual localhost ping | Passed |
| Python subprocess execution | Passed |
| Conditional status detection | Passed |
| Raw output suppression | Passed |
| Reusable monitoring function | Passed |
| Multiple-target processing | Passed |
| Physical device online detection | Passed |
| Physical device offline detection | Passed |
| Timestamp generation | Passed |
| Persistent logging | Passed |
| Invalid IPv4 input | Passed |
| Deliberate logging failure | Passed after correction |
| Command timeout protection | Implemented; not independently tested |
| Ping executable failure | Implemented; not independently tested |

## Skills Practiced

- Python variables and functions
- Conditional logic
- Dictionaries and loops
- String formatting
- Python modules
- Subprocess execution
- IPv4 and ICMP
- File handling
- Exception handling
- Input validation
- Fault injection
- Debugging
- Git version control
- Markdown documentation
- Security-conscious development

## Security Considerations

- Monitor only authorized devices.
- Avoid hardcoding private network addresses.
- Exclude operational logs from version control.
- Remove sensitive information from public screenshots.
- Distinguish device availability failures from
  application execution errors.

## Future Development

Future versions may include:

- Graphical dashboard
- Automatic monitoring intervals
- Configurable device inventory
- Connection history visualization
- Availability statistics
- Cross-platform support
- Improved automated testing

These features are intentionally excluded from
Version 1.0 to maintain a manageable project scope.

## Reflection

One of the most important lessons from this project
was recognizing when a technical obstacle was becoming
a distraction from the primary objective.

Switching away from the virtual machine allowed
development to continue and kept the project focused
on its original requirements.