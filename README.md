# RAMCAssist Agent

[![GitHub](https://img.shields.io/badge/GitHub-Repo-black?logo=github)](https://github.com/IWANTTOGOHOME1/ramcassist-agent)
![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Version](https://img.shields.io/badge/version-v0.1.0-green)
![License](https://img.shields.io/badge/license-MIT-green)
[![Download](https://img.shields.io/badge/Download-Latest-green)](https://github.com/IWANTTOGOHOME1/ramcassist-agent/archive/refs/heads/main.zip)

### 소개
RAMCAssist는 레드아미 마인크래프트 서버 운영의 편의를 위해 제작된 툴입니다.   
별도의 포트포워딩이 필요하지 않으며 어떤 환경에서도 사용할수 있습니다.

### 기능
- 마인크래프트 서버 자동저장
- 전용 GUI로 외부에서 명령어 입력, 로그 감시 등 서버 관리 가능 (RAMCAssist Hub와 연동해야 가능)

### 설치

#### GitHub에서 ZIP파일 받기
1. GitHub [ramcassist-agent 레포지토리][ramcassist-agent-repo]로 이동합니다.
2. 'Code' 를 클릭하고 'Local'메뉴의 Download ZIP을 클릭하여 다운로드 합니다.

또는 [이 링크][download-zip]를 클릭하세요.

#### Python 패키지 다운로드
**RAMCAssist Agent를 실행하기 위해서 반드시 mcrcon이 필요합니다.**  
[이 링크][mcrcon-website]를 클릭해 지시에 따라 다운로드 하거나 Python이 설치된 환경에서 아래 명령어를 입력하세요.
```bash
pip install mcrcon
```
Python을 설치하는 과정 중에 pip를 설치하지 않은 경우 설치가 되지 않을수 있습니다.

#### **파일 위치**
마인크래프트 서버 버킷 폴더에 **ramcassist-agent**폴더를 넣으세요.  
**참고: 폴더의 이름이 반드시 ramcassist-agent가 아니여도 됩니다.  임의로 폴더의 이름을 변경해도 됩니다.**

### 설정
RAMCAssist의 기본 설정입니다.

#### **config.json**

1. **mainserverhost**항목에 메인 서버 주소를 입력합니다.   
**주의**: x.x.x.x인 IPv4 주소도 문자열로 입력해야 합니다.
2. **mainserverport**항목에 메인 서버 포트를 정수형 값으로 입력합니다.
3. **save_delay**는 서버의 자동저장 주기입니다. 초 단위이며 기본은 600초(10분)입니다.
4. **save_comment**는 서버가 저장될때 마인크래프트 서버에 실행할 명령어입니다. 마인크래프트 명령어 형식으로 실행됩니다.

#### **rcon.json**

1. **rcon_host**항목에 마인크래프트 서버 RCON에 접속할 주소를 입력합니다.   
로컬에서 프로그램을 실행할경우 **localhost** 또는 **해당 컴퓨터의 사설 IP 주소**를 입력하세요.
2. **rcon_port**항목에 마인크래프트 서버 RCON의 포트를 정수형 값으로 입력합니다. **주의**: 마인크래프트 서버 버킷 기본설정은 25575입니다. 포트를 변경한 경우 바꾸세요.
3. **rcon_password**은 마인크래프트 서버 RCON에 접속하기 위해 필요한 비밀번호입니다.   
서버 버킷의 **server.properties**파일의 **rcon.password**의 값을 입력하세요.

### 사용법
**ramcassist-agent**의 **src**폴더에서 **ramcassist-agent.py**를 실행하거나  
**ramcassist-agent** 디렉토리에서
```bash
python ramcassist-agent.py
```
을 실행하세요.

### License

This project is licensed under the MIT License.

You are free to use, modify, and distribute this software with proper attribution.

See the LICENSE file for more details.

[ramcassist-agent-repo]: https://github.com/IWANTTOGOHOME1/ramcassist-agent "ramcassist-agent"

[download-zip]: https://github.com/IWANTTOGOHOME1/ramcassist-agent/archive/refs/heads/main.zip "Download ZIP"

[mcrcon-website]: https://pypi.org/project/mcrcon/ "mcrcon"