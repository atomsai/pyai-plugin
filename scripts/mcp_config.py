#!/usr/bin/env python3
"""Print a single hosted PyAI MCP connection. Does not read or write client settings."""
import argparse
import json

PROFILES = ('transcription', 'speech', 'agents', 'telephony', 'sim', 'compliance', 'full')
CLIENTS = ('cursor', 'claude', 'codex', 'vscode', 'factory')
BASE = 'https://api.pyai.com/mcp'


def config(profile, client, require_login=False):
    if profile not in PROFILES or client not in CLIENTS:
        raise ValueError('Unknown PyAI profile or client')
    name = 'pyai' if profile == 'full' else f'pyai-{profile}'
    url = BASE if profile == 'full' else f'{BASE}/{profile}'
    if require_login or client in ('cursor', 'factory'):
        url += '?auth=required'
    if client == 'codex':
        return f'[mcp_servers.{name}]\nurl = "{url}"'
    key = 'servers' if client == 'vscode' else 'mcpServers'
    return json.dumps({key: {name: {'type': 'http', 'url': url}}}, indent=2)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', choices=PROFILES)
    parser.add_argument('--client', required=True, choices=CLIENTS)
    parser.add_argument('--require-login', action='store_true',
                        help='Challenge on initialization (already enabled for Cursor and Factory)')
    args = parser.parse_args()
    print(config(args.profile, args.client, args.require_login))
