"""Local terminal chat with SQLite retrieval."""
import argparse
import hashlib
import platform
import http.client
import json
import os
import re
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import threading
import time

from muse_bridge import paths, calculator_response, checked_footer, files, rewrite, source_footer

MODEL = Path(__file__).resolve().with_name('Qwen3-4B-Q4_K_M.gguf')
HOST = '127.0.0.1'
PORT = 8001
HELP = '/new clears chat history   /paste starts multiline input   /exit quits   /help shows commands'


def thinking_timer(started, stopped):
    while not stopped.is_set():
        seconds = int(time.monotonic() - started)
        print(f'\rThinking... {seconds:2d}s', end='', flush=True)
        stopped.wait(1)


def answer(messages):
    started = time.monotonic()
    # Retrieval modifies the outgoing system prompt. Keep excerpts out of history.
    request = dict(model='gecko', messages=[dict(m) for m in messages])
    calculation = calculator_response(request)
    if calculation:
        result = json.loads(calculation[1])['choices'][0]['message']['content']
        print(result)
        return result

    names = []
    last = request['messages'][-1]
    question = last['content']
    # A generic follow-up has little subject vocabulary of its own.
    if re.fullmatch(r'(?i)(?:what (?:else|now|next|should (?:I|we) (?:do|avoid))|'
                    r'why|how so|tell me more|please explain|continue)[?!. ]*', question):
        for previous in reversed(messages[:-1]):
            if previous['role'] == 'user' and not previous['content'].lower().startswith('calc:'):
                last['content'] = previous['content']
                break
    rewrite(request, names)
    if last['content'] != question and not question.lower().startswith('wiki:'):
        last['content'] = question
    # Surface time-critical guidance before the model starts streaming.
    if 'Broken_Leg_First_Aid.md' in names:
        for name in ('CDC_Earthquake_Mobility.md', 'Broken_Leg_First_Aid.md'):
            if name in names:
                note = paths[name].read_text().partition('\n---\n')[2].strip()
                print(f'\n[{name}] {note}', flush=True)
    request.update(stream=True, temperature=.7, top_p=.8, top_k=20,
                   chat_template_kwargs=dict(enable_thinking=False), max_tokens=4096)
    connection = http.client.HTTPConnection(HOST, PORT, timeout=300)
    parts = []
    finish = None
    stopped = threading.Event()
    timer = None

    def clear_timer():
        if timer is not None and not stopped.is_set():
            stopped.set()
            timer.join()
            print('\r\033[2K', end='', flush=True)

    try:
        print()
        if sys.stdout.isatty():
            timer = threading.Thread(target=thinking_timer, args=(started, stopped), daemon=True)
            timer.start()
        connection.request('POST', '/v1/chat/completions', json.dumps(request),
                           {'Content-Type': 'application/json'})
        reply = connection.getresponse()
        if reply.status != 200:
            raise ValueError(f'Model returned HTTP {reply.status}. Try /new or shorten the message.')
        for line in reply:
            if not line.startswith(b'data:'):
                continue
            data = line[5:].strip()
            if data == b'[DONE]':
                break
            for choice in json.loads(data).get('choices', []):
                text = choice.get('delta', {}).get('content')
                if text:
                    if not parts:
                        clear_timer()
                        print('GECKO> ', end='', flush=True)
                    parts.append(text)
                    print(text, end='', flush=True)
                finish = choice.get('finish_reason') or finish
    finally:
        clear_timer()
        connection.close()
    text = ''.join(parts)
    if not text:
        raise ValueError('No answer received.')
    # A paraphrase can change safety conditions even when all numbers match.
    if 'Snow_Drinking_Water.md' in names and 'Broken_Leg_First_Aid.md' not in names:
        note = paths['Snow_Drinking_Water.md'].read_text().partition('\n---\n')[2].strip()
        if note not in ' '.join(text.split()):
            print(f'\n\n[Snow_Drinking_Water.md] {note}')
    print(checked_footer(text, source_footer(names)) if names else '')
    if finish != 'stop':
        raise ValueError('Incomplete answer. Try a shorter question.')
    return text


def chat():
    try:
        import readline
    except ImportError:
        readline = None
    history = []
    print(HELP)
    while True:
        question = input('\nYou> ').strip()
        if question in ('/exit', '/quit'):
            return
        if question == '/new':
            history.clear()
            if readline:
                readline.clear_history()
            print('History cleared.')
            continue
        if question == '/help':
            print(HELP)
            continue
        if question == '/paste':
            print('Paste your message. Enter /end on its own line to send.')
            question = '\n'.join(iter(input, '/end')).strip()
        if not question:
            continue
        user = dict(role='user', content=question)
        try:
            result = answer(history + [user])
        except (ValueError, TypeError, OSError, http.client.HTTPException) as error:
            print(f'\nRequest failed. {error}')
            continue
        history.extend([user, dict(role='assistant', content=result)])
        while len(history) > 12 or sum(len(m['content']) for m in history) > 12000:
            del history[:2]


def ready():
    connection = http.client.HTTPConnection(HOST, PORT, timeout=1)
    try:
        connection.request('GET', '/health')
        return connection.getresponse().status == 200
    except (OSError, http.client.HTTPException):
        return False
    finally:
        connection.close()


RUNTIME = MODEL.parent / 'Runtime'
MODEL_HASH = 'f6f851777709861056efcdad3af01da38b31223a3ba26e61a4f8bf3a2195813a'


def prepare_model():
    if MODEL.is_file():
        return
    print('Preparing Qwen3-4B from local files…')
    digest = hashlib.sha256()
    with tempfile.TemporaryDirectory(dir=MODEL.parent) as folder:
        output = Path(folder) / MODEL.name
        with output.open('wb') as dest:
            for index in range(50):
                with (RUNTIME / 'Model' / f'qwen.{index:03}').open('rb') as source:
                    for block in iter(lambda: source.read(1024 * 1024), b''):
                        digest.update(block)
                        dest.write(block)
        if digest.hexdigest() != MODEL_HASH:
            raise ValueError('Qwen checksum mismatch. Restore Runtime/Model from Git.')
        output.replace(MODEL)


def select_model(prefer_muse):
    if prefer_muse:
        configured = os.environ.get('MUSE_MODEL')
        muse = (Path(configured).expanduser() if configured else
                MODEL.with_name('Muse-Glimmer-1.5-30B-abliterated-Mix-12G.gguf'))
        if muse.is_file():
            return muse.resolve()
        if configured:
            print(f'Muse model missing at {muse}. Using bundled Qwen3-4B.', file=sys.stderr)
    prepare_model()
    return MODEL


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check prerequisites without starting chat')
    parser.add_argument('--prefer-muse', action='store_true', help='Use Muse if installed, otherwise Qwen3-4B')
    args = parser.parse_args()
    bundled = RUNTIME / 'macOS-arm64' / 'llama-server'
    native = platform.system() == 'Darwin' and platform.machine() == 'arm64'
    server = shutil.which(os.environ.get('LLAMA_SERVER') or
                          (str(bundled) if native else 'llama-server'))
    if not server:
        parser.error('Use an Apple Silicon Mac or set LLAMA_SERVER to a compatible executable.')
    try:
        model = select_model(args.prefer_muse)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if not files:
        parser.error('No searchable documents found. Check MUSE_LIBRARY.')
    label = 'Qwen3-4B' if model == MODEL else model.stem
    print(f'G.E.C.K.O.  |  {label}  |  {len(files):,} local documents')
    if args.check:
        print(server, model.name, sep='\n')
        return

    with socket.socket() as probe:
        if probe.connect_ex((HOST, PORT)) == 0:
            parser.error(f'Port {PORT} is occupied. Close the existing model server first.')
    print('Loading model…')
    with tempfile.TemporaryFile() as log:
        process = subprocess.Popen([server, '--offline', '--no-webui', '--model', str(model), '--alias', 'gecko',
                                    '--host', HOST, '--port', str(PORT), '-c', '16384',
                                    '-np', '1', '-ngl', '99', '-fa', 'on', '--jinja'],
                                   stdin=subprocess.DEVNULL, stdout=log, stderr=log)
        try:
            deadline = time.monotonic() + 120
            while process.poll() is None and time.monotonic() < deadline:
                if ready() and process.poll() is None:
                    chat()
                    return
                time.sleep(.2)
            log.seek(max(0, log.tell()-1500))
            raise SystemExit('Model startup failed.\n' + log.read().decode(errors='replace'))
        finally:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()


def stop(signum, frame):
    raise KeyboardInterrupt


if __name__ == '__main__':
    signal.signal(signal.SIGHUP, stop)
    signal.signal(signal.SIGTERM, stop)
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
