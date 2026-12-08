#!/usr/bin/env python3
"""Minimal USBNetwork SSH helpers for Kindle DX Graphite (192.168.2.2)."""
from __future__ import annotations

import datetime as dt
from pathlib import Path
import socket
import sys
import threading
import time

PROJECT = Path(__file__).resolve().parent.parent
RUNTIME = PROJECT / "runtime"
sys.path.insert(0, str(RUNTIME / "ssh-libs"))
HOST = "192.168.2.2"


class Stopping(Exception):
    pass


def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def open_ssh():
    import paramiko
    client = paramiko.SSHClient()
    try:
        client.load_host_keys(str(RUNTIME / "kindle_known_hosts"))
        client.set_missing_host_key_policy(paramiko.RejectPolicy())
        client.connect(
            HOST,
            port=22,
            username="root",
            password="",
            look_for_keys=False,
            allow_agent=False,
            timeout=5,
            banner_timeout=8,
            auth_timeout=8,
            channel_timeout=8,
        )
        transport = client.get_transport()
        transport.set_keepalive(10)
        transport.sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
        if hasattr(socket, "SIO_KEEPALIVE_VALS"):
            transport.sock.ioctl(socket.SIO_KEEPALIVE_VALS, (1, 10000, 3000))
        return client
    except BaseException:
        client.close()
        raise


def exec_request(channel, text, timeout=5, stop_check=None):
    """Bound exec acknowledgement: Channel.settimeout only covers data I/O."""
    done, errors = threading.Event(), []

    def request():
        try:
            channel.exec_command(text)
        except Exception as exc:
            errors.append(exc)
        finally:
            done.set()

    threading.Thread(target=request, daemon=True, name="kindle-exec-request").start()
    deadline = time.monotonic() + timeout
    while not done.wait(0.1):
        if stop_check and stop_check():
            channel.get_transport().close()
            raise Stopping()
        if time.monotonic() >= deadline:
            channel.get_transport().close()
            raise TimeoutError("SSH exec request timed out")
    if errors:
        raise errors[0]


def command(client, text, timeout=8, stop_check=None, line_validator=None):
    channel = client.get_transport().open_session(timeout=5)
    channel.settimeout(5)
    output, errors = bytearray(), bytearray()
    deadline = time.monotonic() + timeout
    try:
        exec_request(channel, text, timeout=min(5, timeout), stop_check=stop_check)
        while True:
            if stop_check and stop_check():
                raise Stopping()
            for ready, receive, target in (
                (channel.recv_ready, channel.recv, output),
                (channel.recv_stderr_ready, channel.recv_stderr, errors),
            ):
                while ready():
                    data = receive(4096)
                    if not data:
                        break
                    target.extend(data)
                    if len(output) + len(errors) > 16384:
                        raise RuntimeError("SSH command output exceeded 16 KiB")
            if line_validator is not None and b"\n" in output:
                line = output.split(b"\n", 1)[0].decode("utf-8", "replace")
                line_validator(line)
                return line
            if channel.exit_status_ready() and not channel.recv_ready() and not channel.recv_stderr_ready():
                status = channel.recv_exit_status()
                if status != 0:
                    raise RuntimeError(
                        "Remote command failed (%s): %s"
                        % (status, errors.decode("utf-8", "replace")[:1000])
                    )
                return output.decode("utf-8", "replace")
            if time.monotonic() >= deadline:
                raise TimeoutError(
                    "Remote command timed out: stdout=%r stderr=%r eof=%s closed=%s exit_status=%s"
                    % (
                        bytes(output[:160]),
                        bytes(errors[:160]),
                        channel.eof_received,
                        channel.closed,
                        channel.exit_status_ready(),
                    )
                )
            time.sleep(0.05)
    finally:
        channel.close()
