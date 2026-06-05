# Osaka CTF - Lessons Learned

## Problem 1: Format String Leak Parsing Error

**Error:**
```
ValueError: invalid literal for int() with base 16: b'DEBUG ba10f0'
```

**Root Cause:**
Server echoes back `DEBUG ` prefix before the leaked hex values. The original parser looked for the first hex character, but `D` in `DEBUG` is a valid hex char, so it included the entire prefix.

**Fix:**
```python
if b"DEBUG " in leak_str:
    leak_str = leak_str.split(b"DEBUG ", 1)[1]
```

**Rule:** Always check actual server response format before writing parsers. Don't assume the response starts cleanly with data.

---

## Problem 2: ConnectionResetError on recv (DEBUG)

**Error:**
```
ConnectionResetError: [Errno 104] Connection reset by peer
```

**Root Cause:**
The DEBUG format string command crashes the FTP server. The connection resets while `recv()` is still reading data.

**Fix:**
```python
except (socket.timeout, ConnectionResetError, OSError):
    break
```

**Rule:** When exploiting vulnerable services, always catch `ConnectionResetError` and `OSError` in recv loops. The server crashing mid-response is expected behavior.

---

## Problem 3: ConnectionResetError on send (RETR)

**Error:**
```
ConnectionResetError: [Errno 104] Connection reset by peer
```
on `s.send(b"RETR " + buf + b"\r\n")`

**Root Cause:**
The buffer overflow crashes the server immediately. The `send()` call may fail even though the payload reached the target.

**Fix:**
```python
try:
    s.send(b"RETR " + buf + b"\r\n")
except (ConnectionResetError, BrokenPipeError, OSError):
    pass
```

**Rule:** Buffer overflow exploits will crash the target. Wrap the send in try/except — a ConnectionResetError does NOT mean the exploit failed.

---

## Problem 4: Need to Reconnect After DEBUG Leak

**Root Cause:**
The DEBUG format string crashes or destabilizes the FTP server. The same socket cannot be reused for the RETR exploit.

**Fix:**
Close the old socket, wait for the server to restart with a retry loop, then reconnect and login again before sending RETR.

```python
for attempt in range(10):
    try:
        s = ftp_connect(args.rhost, args.rport)
        break
    except (ConnectionRefusedError, socket.timeout, OSError):
        time.sleep(5)
```

**Rule:** When an exploit has multiple stages (leak → overflow), assume each stage may kill the connection. Design for reconnection between stages.

---

## Problem 5: Chinese Characters Garbled in Reverse Shell

**Symptom:**
All Chinese print statements displayed as `???` on the target.

**Root Cause:**
Windows reverse shell uses a codepage that doesn't support UTF-8 Chinese characters.

**Fix:**
Write all exploit output in English.

**Rule:** Exploit scripts must use English-only output. The target environment's encoding is unpredictable.

---

## Problem 6: CreateProcessAsUser Fails Silently

**Symptom:**
`[Dbg]::Run()` executes without error, but `whoami` output shows `osaka\wilson` instead of `nt authority\system`.

**Root Cause:**
`CreateProcessAsUser` requires `SeAssignPrimaryTokenPrivilege`, which Wilson does NOT have. The API call fails silently — it creates the process but with the caller's own token.

**Fix:**
Use **Parent PID Spoofing** instead. This technique uses `CreateProcessW` with `PROC_THREAD_ATTRIBUTE_PARENT_PROCESS` set to a SYSTEM process (winlogon). The child process inherits the parent's token. This only requires the ability to open the parent process, which `SeDebugPrivilege` provides.

```csharp
// Key difference: EXTENDED_STARTUPINFO_PRESENT flag + attribute list
UpdateProcThreadAttribute(attrList, 0, (IntPtr)0x00020000,
    ref parentHandle, (IntPtr)IntPtr.Size, IntPtr.Zero, IntPtr.Zero);
CreateProcessW(null, cmd, ..., 0x00080010, ..., ref si, out pi);
```

**Rule:** `SeDebugPrivilege` ≠ `SeAssignPrimaryTokenPrivilege`. For SeDebugPrivilege escalation, always use Parent PID Spoofing, not CreateProcessAsUser.

---

## Problem 7: Import-Module Fails for .ps1 with C# Types

**Symptom:**
```
Unable to find type [MyProcess].
```
after both `Import-Module` and dot-sourcing (`. .\psgetsys.ps1`).

**Root Cause:**
The downloaded file was likely empty or corrupted (download via `iwr` in a reverse shell can be unreliable). No error was shown because the file existed but had no content.

**Fix:**
1. Always verify downloaded files: `Get-Content file.ps1 | Select-Object -First 5`
2. Prefer inline C# code via `Add-Type` — no file download dependency.

**Rule:** In reverse shells, always verify file downloads before using them. Prefer self-contained inline payloads over downloading external scripts.

---

## Problem 8: C# String Escape in PowerShell Here-String

**Bug:**
```csharp
CreateProcessAsUser(..., "C:\", ref si, out pi);
```

**Root Cause:**
Inside a PowerShell single-quoted here-string (`@'...'@`), the content is passed literally to the C# compiler. In C#, `\"` is an escaped double-quote, so `"C:\"` is a string containing `C:` followed by an unterminated quote.

**Fix:**
```csharp
CreateProcessAsUser(..., "C:\\", ref si, out pi);
```

**Rule:** PowerShell here-strings don't interpret escapes, but the C# compiler does. Always use `\\` for backslashes in C# code inside here-strings.

---

## Summary Checklist for Future BOF + PrivEsc Labs

- [ ] Wrap all `recv()` and `send()` in try/except for ConnectionResetError
- [ ] Design for reconnection between exploit stages
- [ ] Parse server responses based on actual observed format, not assumptions
- [ ] All exploit output in English only
- [ ] SeDebugPrivilege → Parent PID Spoofing, NOT CreateProcessAsUser
- [ ] Verify file downloads in reverse shells before use
- [ ] Prefer inline C# payloads over external script downloads
- [ ] Double-check string escaping when embedding C# in PowerShell
- [ ] Add retry logic for initial connection (server may need time to start)
- [ ] Always test privesc with `whoami` before attempting the real operation
