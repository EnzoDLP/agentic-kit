#!/usr/bin/env python3
"""Show which projects hold an up-to-date copy of the kit.

Run from anywhere, with the projects' parent folder (default: the folder that holds the kit's own
checkout's parent, e.g. ~/Desktop/Projets when the kit is at ~/Desktop/Projets/Perso/agentic-kit):
    python3 <kit checkout>/scripts/status.py [<folder>...]

The reference is this checkout's HEAD, so pull it first. Each project found with a
.claude/agentic-kit folder (up to three levels down) is listed with its mode, its layers and how
many kit commits it is behind. Nothing is changed and nothing is fetched.
"""
import json
import os
import subprocess
import sys

KIT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'node_modules', '.git', 'ios', 'android', 'build', 'dist', '.expo'}


def git(cwd, *args):
    r = subprocess.run(['git', '-C', cwd, *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def find_projects(root, depth=3):
    if depth < 0 or not os.path.isdir(root):
        return
    if os.path.isdir(os.path.join(root, '.claude', 'agentic-kit')):
        yield root
        return
    for name in sorted(os.listdir(root)):
        path = os.path.join(root, name)
        if name not in SKIP and not name.startswith('.') and os.path.isdir(path) \
                and os.path.realpath(path) != KIT_ROOT:
            yield from find_projects(path, depth - 1)


def status(project, head):
    kit = os.path.join(project, '.claude', 'agentic-kit')
    commit = git(kit, 'rev-parse', 'HEAD')
    if not commit:
        return 'kit folder empty (run git submodule update --init)'
    if commit == head:
        return 'up to date'
    if git(KIT_ROOT, 'merge-base', '--is-ancestor', commit, head) is not None:
        behind = git(KIT_ROOT, 'rev-list', '--count', f'{commit}..{head}')
        return f'{behind} commit(s) behind'
    return f'at {commit[:7]}, not in this checkout (ahead, or pull the kit)'


def main(roots):
    head = git(KIT_ROOT, 'rev-parse', 'HEAD')
    if not head:
        sys.exit('status.py: run it from a git checkout of the kit')
    roots = roots or [os.path.dirname(os.path.dirname(KIT_ROOT))]
    print(f'Kit reference: {head[:7]} ({KIT_ROOT})\n')
    found = False
    for root in roots:
        for project in find_projects(os.path.abspath(os.path.expanduser(root))):
            found = True
            state_path = os.path.join(project, '.claude', 'agentic-kit.state.json')
            state = json.load(open(state_path)) if os.path.exists(state_path) else {}
            mode = state.get('mode') or ('local' if state.get('local') else 'shared')
            layers = ', '.join(state.get('layers', [])) or 'not linked'
            print(f'{status(project, head):<45} {project}\n{"":<45} {mode}: {layers}')
    if not found:
        print('No project with .claude/agentic-kit found.')


if __name__ == '__main__':
    main(sys.argv[1:])
