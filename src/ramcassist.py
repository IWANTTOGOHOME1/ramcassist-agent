# Redarmy Minecraft Server Assistant

import json
from mcrcon import MCRcon
import socket
import threading
import time
import datetime
import urllib.request
from pathlib import Path
from typing import Any

LOGO = [
    " ",
    " ######     ##     ##   ##    ####     ##      #####    #####   ######    #####   ######  ",
    " ##   ##    ##     ##   ##   ##  ##    ##     ##   ##  ##   ##    ##     ##   ##    ##    ",
    " ##   ##   ####    ### ###  ##        ####    ##       ##         ##     ##         ##    ",
    " ######    ## #    ## # ##  ##        ## #     #####    #####     ##      #####     ##    ",
    " ## ##    ######   ## # ##  ##       ######        ##       ##    ##          ##    ##    ",
    " ##  ##   ##   #   ##   ##   ##  ##  ##   #   ##   ##  ##   ##    ##     ##   ##    ##    ",
    " ##   ## ###   ##  ##   ##    ####  ###   ##   #####    #####   ######    #####     ##    "
    "\n"
]

BASE_DIR = Path(__file__).resolve().parent
BUCKET_DIR = BASE_DIR.parent.parent

CONFIG_PATH = BASE_DIR / "config.json"

with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    config = json.load(f)

MAIN_SERVER_HOST = config["mainserverhost"]
MAIN_SERVER_PORT = int(config["mainserverport"])

LOG_PATH = BUCKET_DIR / "logs" / "latest.log"
SAVE_DELAY = int(config["save_delay"])
SAVE_COMMENT = config["save_comment"]

RCON_CONFIG_PATH = BASE_DIR / "rcon.json"

with open(RCON_CONFIG_PATH, "r", encoding="utf-8") as f:
    rcon_config = json.load(f)

RCON_HOST = rcon_config["rcon_host"]
RCON_PORT = int(rcon_config["rcon_port"])
RCON_PASSWORD = rcon_config["rcon_password"]

with urllib.request.urlopen("https://api.ipify.org") as response:
    PUBLIC_IP = response.read().decode()

def send_json(data: dict):
    try:
        payload = json.dumps(data, ensure_ascii=False) + "\n"
        client.sendall(payload.encode("utf-8"))
    except Exception as e:
        log("SERVER", f"데이터 전송 실패: {e}")

def send_server_info():
    packet = {
        "type": "server_info",
        "public_ip": PUBLIC_IP,
        "rcon_host": RCON_HOST,
        "rcon_port": RCON_PORT,
        "log_path": LOG_PATH,
        "save_delay": SAVE_DELAY,
        "timestamp": datetime.datetime.now().isoformat()
    }
    send_json(packet)

# 서버 명령 처리
def handle_server_packet(packet: dict[str, Any]):
    packet_type = packet.get("type")

    if packet_type == "command":
        command = packet.get("command", "")
        if not command:
            return

        log("SERVER", f"명령 수신: {command}")

        try:
            result = rcon_run_command(command)
            send_json(
                {
                    "type": "command_result",
                    "command": command,
                    "success": True,
                    "result": result,
                    "timestamp": datetime.datetime.now().isoformat()
                }
            )
        except Exception as e:
            send_json(
                {
                    "type": "command_result",
                    "command": command,
                    "success": False,
                    "result": str(e),
                    "timestamp": datetime.datetime.now().isoformat()
                }
            )

    elif packet_type == "ping":
        send_json(
            {
                "type": "pong",
                "timestamp": datetime.datetime.now().isoformat()
            }
        )

    elif packet_type == "server_info_request":
        send_server_info()

    else:
        log("SERVER", f"알 수 없는 패킷 타입: {packet_type}")

def log(log_type, message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] ({log_type}) {message}")

def rcon_run_command(command: str):
    with MCRcon(RCON_HOST, RCON_PASSWORD, port=RCON_PORT) as mcr:
        return mcr.command(command.strip())

def autosave():
    log("AUTOSAVE", "자동저장이 시작되었습니다.")
    while True:
        try:
            rcon_run_command(SAVE_COMMENT)
            response = rcon_run_command("save-all flush")
            log("AUTOSAVE", f"게임을 저장했습니다. {response}")
        except Exception as e:
            log("AUTOSAVE", f"게임을 저장하지 못했습니다. {e}")
        time.sleep(SAVE_DELAY)

def server_connect():
    global client

    while True:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            client.connect((MAIN_SERVER_HOST, MAIN_SERVER_PORT))
            break
        except:
            log("SERVER", f"서버 접속 실패! 10초 후 다시 시도합니다.")
            try:
                client.close()
            except:
                pass
            time.sleep(10)
    
    log("SERVER", "메인 서버에 연결되었습니다.")
    send_server_info()
    server_data_receiving = threading.Thread(target=server_data_receive, daemon=True)
    server_data_receiving.start()
    
def server_data_receive():
    global client
    buffer = ""

    while True:
        try:
            data = client.recv(4096).decode()

            if not data:
                break

            buffer += data
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                line = line.strip()
                if not line:
                    continue

                packet = json.loads(line)
                handle_server_packet(packet)

        except Exception as e:
            log("SERVER", f"수신 오류: {e}")
            break
    
    log("SERVER", "서버 연결 끊김! 10초 후 다시 시도합니다.")
    client.close()
    buffer = ""
    time.sleep(10)
    server_connect()

def log_helper():
    global client

    log("LOG", f"로그를 읽고 전송을 시작합니다. 로그파일 경로: {LOG_PATH}")

    while True:
        try:
            with open(LOG_PATH, "r", encoding="utf-8", errors="ignore") as f:
                f.seek(0, 2)  # 파일 끝으로 이동

                while True:
                    line = f.readline()

                    if not line:
                        time.sleep(0.05)
                        continue

                    line = line.rstrip("\r\n")
                    if not line:
                        continue

                    send_json(
                        {
                            "type": "log_line",
                            "message": line,
                            "timestamp": datetime.datetime.now().isoformat()
                        }
                    )

        except Exception as e:
            log("LOG", f"로그 읽기 및 전송중 오류 발생: {e}")
            time.sleep(1)

if __name__ == "__main__":
    for l in LOGO:
        print(l)
        time.sleep(0.1)
    print("Redarmy Minecraft Server Assistant")
    time.sleep(1)

    autosaving = threading.Thread(target=autosave)
    autosaving.start()
    
    server_connecting = threading.Thread(target=server_connect)
    server_connecting.start()
    # server_connect()
    
    helping_log = threading.Thread(target=log_helper)
    helping_log.start()